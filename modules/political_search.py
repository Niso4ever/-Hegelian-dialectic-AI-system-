import dspy
import os
from dspy.retrieve.tavily_rm import TavilyRM

class PoliticalSearchSignature(dspy.Signature):
    """
    Generate a targeted search query to understand the GEOPOLITICAL constraints of a topic.
    Focus on:
    1. Active Conflicts, Sanctions, and Trade Wars.
    2. Regulatory Barriers and Treaty Obligations.
    3. State Actor Interests and 'Realpolitik' leverage points.
    4. **Failed Precedents & Physical Risks (e.g. Honduras/Próspera ZEDA, SEZ revocations, Land tenure issues).**
    """
    topic = dspy.InputField()
    query = dspy.OutputField(desc="Search query optimized for political risk analysis")

class PoliticalSearch(dspy.Module):
    def __init__(self, max_hops=2):
        super().__init__()
        self.max_hops = max_hops
        self.generate_query = dspy.ChainOfThought(PoliticalSearchSignature)
        self.retriever = TavilyRM(k=3)

    def forward(self, topic):
        # Generate targeted query
        query_pred = self.generate_query(topic=topic)
        search_query = query_pred.query
        
        # specific hardcoded override for this context to ensure retrieval
        if "Network State" in topic or "Startup Cities" in topic:
            search_query += " Honduras Próspera arbitration MENA sovereign compute"

        # Retrieve Context
        results = self.retriever(search_query)
        return results
