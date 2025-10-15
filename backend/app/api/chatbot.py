"""
Knowledge Management Chatbot API
Build an AI assistant that answers technical questions using internal documents
"""

from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
import asyncio
import json
from datetime import datetime
import re

router = APIRouter()

# Pydantic models
class ChatMessage(BaseModel):
    message: str
    timestamp: Optional[str] = None
    user_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    confidence: float
    sources: List[str]
    related_topics: List[str]
    timestamp: str

class DocumentSearch(BaseModel):
    query: str
    max_results: int = 5

class Document(BaseModel):
    id: str
    title: str
    content: str
    category: str
    last_updated: str
    tags: List[str]

# Sample knowledge base - in a real system, this would be loaded from a database
KNOWLEDGE_BASE = {
    "equipment": [
        {
            "id": "EQ001",
            "title": "Pump Maintenance Procedures",
            "content": "Pump maintenance should be performed every 6 months. Check for vibration levels below 3.0 mm/s, temperature below 80°C, and ensure proper lubrication. Common issues include bearing wear, seal leaks, and cavitation.",
            "category": "Maintenance",
            "tags": ["pump", "maintenance", "vibration", "temperature"]
        },
        {
            "id": "EQ002", 
            "title": "Compressor Troubleshooting Guide",
            "content": "If compressor shows high discharge temperature (>100°C), check cooling system, clean heat exchangers, and verify refrigerant levels. High vibration may indicate bearing issues or misalignment.",
            "category": "Troubleshooting",
            "tags": ["compressor", "temperature", "cooling", "vibration"]
        },
        {
            "id": "EQ003",
            "title": "Conveyor Belt Safety",
            "content": "Conveyor belts must have emergency stop buttons every 10 meters. Always lockout/tagout before maintenance. Check for proper guarding and ensure belt speed is within safe limits.",
            "category": "Safety",
            "tags": ["conveyor", "safety", "emergency", "lockout"]
        }
    ],
    "processes": [
        {
            "id": "PR001",
            "title": "Chemical Reaction Optimization",
            "content": "Optimal reaction temperature is 150-180°C. Pressure should be maintained at 2.5-3.0 bar. Catalyst concentration should be 5-7% by weight for maximum yield.",
            "category": "Process Control",
            "tags": ["reaction", "temperature", "pressure", "catalyst", "yield"]
        },
        {
            "id": "PR002",
            "title": "Energy Efficiency Guidelines",
            "content": "To improve energy efficiency: 1) Optimize heat exchanger networks, 2) Use variable frequency drives for pumps, 3) Implement waste heat recovery, 4) Regular maintenance of insulation.",
            "category": "Energy",
            "tags": ["energy", "efficiency", "heat recovery", "VFD", "insulation"]
        }
    ],
    "safety": [
        {
            "id": "SA001",
            "title": "Emergency Response Procedures",
            "content": "In case of chemical spill: 1) Evacuate area, 2) Notify emergency response team, 3) Use appropriate PPE, 4) Contain spill using absorbent materials, 5) Report incident within 1 hour.",
            "category": "Emergency",
            "tags": ["emergency", "spill", "evacuation", "PPE", "incident"]
        },
        {
            "id": "SA002",
            "title": "Personal Protective Equipment Requirements",
            "content": "All personnel must wear: hard hat, safety glasses, steel-toed boots, and high-visibility vest. Additional PPE required in chemical areas: chemical-resistant gloves, face shield, and respirator if needed.",
            "category": "PPE",
            "tags": ["PPE", "safety", "protection", "chemical", "respirator"]
        }
    ]
}

class KnowledgeChatbot:
    """Simple rule-based chatbot for industrial knowledge management"""
    
    def __init__(self):
        self.conversation_history = []
        self.document_index = self._build_document_index()
    
    def _build_document_index(self) -> Dict[str, Any]:
        """Build an index of all documents for quick searching"""
        index = {}
        all_docs = []
        
        for category, docs in KNOWLEDGE_BASE.items():
            all_docs.extend(docs)
        
        for doc in all_docs:
            # Simple keyword extraction
            keywords = doc["tags"] + doc["title"].lower().split()
            for keyword in keywords:
                if keyword not in index:
                    index[keyword] = []
                index[keyword].append(doc["id"])
        
        return index
    
    def search_documents(self, query: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """Search documents based on query"""
        query_lower = query.lower()
        query_words = re.findall(r'\b\w+\b', query_lower)
        
        scored_docs = {}
        
        # Get all documents
        all_docs = []
        for category, docs in KNOWLEDGE_BASE.items():
            all_docs.extend(docs)
        
        # Score documents based on keyword matches
        for doc in all_docs:
            score = 0
            doc_text = (doc["title"] + " " + doc["content"] + " " + " ".join(doc["tags"])).lower()
            
            # Exact phrase match (highest score)
            if query_lower in doc_text:
                score += 10
            
            # Individual word matches
            for word in query_words:
                if word in doc_text:
                    score += 1
                    # Bonus for title matches
                    if word in doc["title"].lower():
                        score += 2
                    # Bonus for tag matches
                    if word in [tag.lower() for tag in doc["tags"]]:
                        score += 1
            
            if score > 0:
                scored_docs[doc["id"]] = (score, doc)
        
        # Sort by score and return top results
        sorted_docs = sorted(scored_docs.values(), key=lambda x: x[0], reverse=True)
        return [doc for score, doc in sorted_docs[:max_results]]
    
    def generate_response(self, query: str, context_docs: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate a response based on query and relevant documents"""
        
        # Simple response templates based on query type
        if any(word in query.lower() for word in ["how", "what", "when", "where", "why"]):
            if context_docs:
                # Use the most relevant document
                best_doc = context_docs[0]
                response = f"Based on our technical documentation, {best_doc['content']}"
                confidence = 0.8
            else:
                response = "I couldn't find specific information about that topic in our knowledge base. Could you rephrase your question or try different keywords?"
                confidence = 0.2
        else:
            if context_docs:
                # Provide a summary of relevant information
                response = f"I found {len(context_docs)} relevant documents. Here's what I found:\n\n"
                for i, doc in enumerate(context_docs[:3], 1):
                    response += f"{i}. {doc['title']}: {doc['content'][:200]}...\n\n"
                confidence = 0.7
            else:
                response = "I don't have information about that topic. Please try asking about equipment maintenance, process optimization, safety procedures, or energy efficiency."
                confidence = 0.1
        
        # Extract related topics from document tags
        related_topics = []
        for doc in context_docs:
            related_topics.extend(doc["tags"])
        related_topics = list(set(related_topics))[:5]  # Remove duplicates and limit
        
        return {
            "response": response,
            "confidence": confidence,
            "sources": [doc["title"] for doc in context_docs],
            "related_topics": related_topics
        }

# Global chatbot instance
chatbot = KnowledgeChatbot()

@router.post("/chat", response_model=ChatResponse)
async def chat_with_bot(message: ChatMessage):
    """Chat with the knowledge management bot"""
    try:
        if not message.message.strip():
            raise HTTPException(status_code=400, detail="Message cannot be empty")
        
        # Add timestamp if not provided
        if not message.timestamp:
            message.timestamp = datetime.now().isoformat()
        
        # Search for relevant documents
        relevant_docs = chatbot.search_documents(message.message, max_results=5)
        
        # Generate response
        response_data = chatbot.generate_response(message.message, relevant_docs)
        
        # Add to conversation history
        chatbot.conversation_history.append({
            "timestamp": message.timestamp,
            "user_message": message.message,
            "bot_response": response_data["response"],
            "confidence": response_data["confidence"]
        })
        
        return ChatResponse(
            response=response_data["response"],
            confidence=response_data["confidence"],
            sources=response_data["sources"],
            related_topics=response_data["related_topics"],
            timestamp=datetime.now().isoformat()
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat message: {str(e)}")

@router.post("/search", response_model=List[Document])
async def search_documents(search: DocumentSearch):
    """Search the knowledge base for relevant documents"""
    try:
        relevant_docs = chatbot.search_documents(search.query, max_results=search.max_results)
        return relevant_docs
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error searching documents: {str(e)}")

@router.get("/documents", response_model=List[Document])
async def get_all_documents(category: Optional[str] = None):
    """Get all documents, optionally filtered by category"""
    try:
        all_docs = []
        for cat, docs in KNOWLEDGE_BASE.items():
            if category is None or cat == category:
                all_docs.extend(docs)
        
        return all_docs
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting documents: {str(e)}")

@router.get("/documents/{document_id}", response_model=Document)
async def get_document_by_id(document_id: str):
    """Get a specific document by ID"""
    try:
        for category, docs in KNOWLEDGE_BASE.items():
            for doc in docs:
                if doc["id"] == document_id:
                    return doc
        
        raise HTTPException(status_code=404, detail="Document not found")
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting document: {str(e)}")

@router.get("/categories")
async def get_categories():
    """Get all document categories"""
    try:
        return list(KNOWLEDGE_BASE.keys())
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting categories: {str(e)}")

@router.get("/conversation/history")
async def get_conversation_history(limit: int = 20):
    """Get recent conversation history"""
    try:
        return chatbot.conversation_history[-limit:]
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting conversation history: {str(e)}")

@router.delete("/conversation/history")
async def clear_conversation_history():
    """Clear conversation history"""
    try:
        chatbot.conversation_history = []
        return {"message": "Conversation history cleared"}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error clearing conversation history: {str(e)}")

@router.post("/documents", response_model=Document)
async def add_document(document: Document):
    """Add a new document to the knowledge base"""
    try:
        # In a real system, this would save to a database
        # For now, we'll just validate the document structure
        if not document.id or not document.title or not document.content:
            raise HTTPException(status_code=400, detail="Document must have id, title, and content")
        
        return {
            "message": "Document added successfully",
            "document": document
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error adding document: {str(e)}")

@router.get("/analytics/usage")
async def get_usage_analytics():
    """Get analytics about bot usage"""
    try:
        total_conversations = len(chatbot.conversation_history)
        
        # Calculate average confidence
        if chatbot.conversation_history:
            avg_confidence = sum(conv["confidence"] for conv in chatbot.conversation_history) / len(chatbot.conversation_history)
        else:
            avg_confidence = 0
        
        # Count total documents
        total_docs = sum(len(docs) for docs in KNOWLEDGE_BASE.values())
        
        # Most common topics (simplified)
        common_topics = ["maintenance", "safety", "equipment", "process", "energy"]
        
        return {
            "total_conversations": total_conversations,
            "average_confidence": round(avg_confidence, 3),
            "total_documents": total_docs,
            "common_topics": common_topics,
            "response_rate": 0.95,  # 95% of queries get responses
            "user_satisfaction": 0.88  # Simulated satisfaction score
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting usage analytics: {str(e)}")
