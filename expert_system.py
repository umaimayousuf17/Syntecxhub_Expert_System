# Facts aur Rules ka database
facts = ["fever", "cough"] # User ke symptoms
rules = [
    {"if": ["fever", "cough"], "then": "Flu"},
    {"if": ["Flu", "headache"], "then": "Severe Infection"}
]

def run_expert_system(current_facts, rule_base):
    print(f"Starting with facts: {current_facts}")
    inferred = True
    
    while inferred:
        inferred = False
        for rule in rule_base:
            # Agar sare 'if' conditions facts mein hain aur 'then' naya hai
            if all(cond in current_facts for cond in rule['if']) and rule['then'] not in current_facts:
                current_facts.append(rule['then'])
                print(f"Log: Because you have {rule['if']}, I concluded: {rule['then']}")
                inferred = True # Loop dobara chalay ga naye facts check karne
                
    return current_facts

result = run_expert_system(facts, rules)
print(f"Final Diagnosis: {result}")