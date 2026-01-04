import dspy
from ELF_Agent import ELFAgent
from dotenv import load_dotenv

load_dotenv()

def run_test():
    # Initialize Agent (No compiled path, just raw logic + search)
    agent = ELFAgent()
    
    # Configure Gemini
    lm = dspy.LM(model="gemini/gemini-2.0-flash-exp")
    dspy.configure(lm=lm)
    
    topics = [
        "How to defend a Network State from Physical Invasion?",
        "Honduras Próspera vs The State: What is the solution?",
        "Why is MENA the future of AI Compute?"
    ]
    
    for topic in topics:
        print(f"\n[*] Testing Topic: {topic}")
        pred = agent(topic=topic)
        print(f"--- Technical Ideal ---")
        print(pred.technical_ideal)
        print(f"\n--- Final Realpolitik Policy ---")
        print(pred.final_policy)
        print("-" * 60)

if __name__ == "__main__":
    run_test()
