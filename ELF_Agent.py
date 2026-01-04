import dspy
from modules.political_search import PoliticalSearch
from modules.skill_adapter import SkillAdapter

class Thesis(dspy.Signature):
    """
    Your task is to construct a thoughtful and well-reasoned response to a complex socio-economic, technological, or global issue (e.g. Network States, Startup Cities, Energy Markets).
    
    Structure your response:
    1. **Understanding the Topic**: Identify key stakeholders (States, Corporations, Citizens) and context.
    2. **Reasoned Argument**: Assess socio-economic and technological implications (e.g. Sovereignty vs. Efficiency).
    3. **Ideal Scenario**: Propose a 'Frictionless Ideal' that maximizes benefits (e.g. Distributed Governance).
    4. **Feasibility**: Balance idealism with pragmatic 'Realpolitik' implementation.
    
    Specifically for 'Startup Cities' or 'Network States', address:
    - **Regulatory Arbitrage**: How to leverage jurisdiction as a service.
    - **Physical Layer**: Energy, defense, and land tenure risks.
    - **Sovereign Negotiation**: Treaty-based protections (e.g. ICSID arbitration).
    """
    input = dspy.InputField()
    response = dspy.OutputField(desc="The Frictionless Ideal")

class DiplomaticIntegration(dspy.Signature):
    """
    The Statesman's Review: Merge the Technical Solution with Geopolitical Reality.
    1. Acknowledge the Technical Merit (Entropy Reduction).
    2. Identify Political/Legal Blockers from the Context.
    3. Propose a 'Realpolitik' Implementation Strategy (Treaties, Funding, Waivers).
    4. **CRITICAL: Do NOT use Cryptography/Tech to solve Physical/Military problems (e.g. 'Encryption' does not stop 'Eviction'). Prioritize Law, Land, and Diplomacy over Code.**
    """
    technical_solution = dspy.InputField()
    political_context = dspy.InputField(desc="Conflicts, Laws, and Interests")
    final_policy = dspy.OutputField(desc="The actionable, politically-viable roadmap")

class ELFAgent(dspy.Module):
    def __init__(self, compiled_path=None, skill_files=None):
        super().__init__()
        self.search = PoliticalSearch(max_hops=2)
        self.generate_thesis = dspy.ChainOfThought(Thesis)
        self.diplomat = dspy.ChainOfThought(DiplomaticIntegration)
        
        # Load Intelligence (Base + Skills)
        if compiled_path:
            SkillAdapter.merge_skills(self, compiled_path, skill_files)
    
    def forward(self, topic):
        # 1. Gather Intelligence (Simba/Tavily)
        context = self.search(topic)
        
        # 2. Formulate Technical Ideal (Thesis)
        # We pass the Search Context into the input to ground the thesis
        technical_ideal = self.generate_thesis(input=f"Topic: {topic}\nContext: {context}")
        
        # 3. Apply Realpolitik Verification (Diplomat)
        final_policy = self.diplomat(
            technical_solution=technical_ideal.response, 
            political_context=context
        )
        
        return dspy.Prediction(
            context=context,
            technical_ideal=technical_ideal.response,
            final_policy=final_policy.final_policy
        )
