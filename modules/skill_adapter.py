import json
import os
import dspy

class SkillAdapter:
    """
    Manages the loading and merging of separate 'Skill' JSONs onto a Base Brain.
    This prevents overfitting by keeping the Base Brain (Golden) read-only
    and treating new training as modular add-ons.
    """
    
    @staticmethod
    def merge_skills(agent, base_path, skill_paths=None):
        """
        1. Load Base Brain (Classic load).
        2. Iterate through skill_paths.
        3. For each skill, inject the traces/demos into the matching modules.
        """
        
        # 1. Load Base Brain
        if base_path and os.path.exists(base_path):
            print(f"[*] Adapter: Loading Base Brain from {base_path}...")
            agent.load(base_path)
        else:
            print(f"[!] Adapter: Base Brain not found at {base_path}. Starting Empty.")

        if not skill_paths:
            return

        # 2. Merge Skills
        for skill_path in skill_paths:
            if not os.path.exists(skill_path):
                print(f"[!] Adapter: Skill file {skill_path} not found. Skipping.")
                continue
                
            print(f"[*] Adapter: Merging Skill Layer: {os.path.basename(skill_path)}...")
            with open(skill_path, 'r') as f:
                skill_data = json.load(f)
                
            # Logic: Iterate through modules in the JSON
            # Structure of compiled json: { "module_name": { "demos": [...], "signature": ... } }
            for module_name, module_data in skill_data.items():
                # Find the matching sub-module in the agent
                # e.g. agent.generate_thesis
                if hasattr(agent, module_name):
                    target_module = getattr(agent, module_name)
                    
                    if isinstance(target_module, dspy.Predict):
                         # Safely append new demos
                        new_demos = module_data.get('demos', [])
                        if new_demos:
                            # dspy.Predict stores demos in .demos
                            # We create dspy.Example objects from the dicts
                            current_demos = target_module.demos
                            
                            # Simple append (duplicates possible, but acceptable for few-shot)
                            # We deserialize the json dicts back into Examples
                            deserialized_demos = [dspy.Example(**d) for d in new_demos]
                            
                            target_module.demos.extend(deserialized_demos)
                            print(f"    -> Added {len(deserialized_demos)} traces to {module_name}")
                else:
                    print(f"    [!] Warning: Skill targets unknown module '{module_name}'. Ignored.")

        print("[*] Adapter: Merge Complete. Agent is ready.")
