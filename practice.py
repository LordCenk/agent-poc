import json
import time

# --- LLM Abstraction ---
def call_llm(system_prompt: str, user_prompt: str) -> str:
    """
    Mock LLM call. In a real system, you'd replace this with:
    openai.ChatCompletion.create(...) or google.generativeai.generate_content(...)
    """
    # print(f"\n[Mock API Request] System: {system_prompt[:30]}... User: {user_prompt[:30]}...")
    time.sleep(1) # Simulate API latency

    # Mock responses based on the agent's role (detected via system_prompt)
    if "planner" in system_prompt.lower():
        # Mock planner breaking down a task
        return json.dumps({
            "steps": [
                "Research the topic",
                "Draft the content",
                "Format the final output"
            ]
        })
    elif "executor" in system_prompt.lower():
        # Mock executor performing a step
        step_name = user_prompt.splitlines()[0].replace('Step to execute: ', '')
        if "Research" in step_name:
            return "Found 3 key points: 1. Multi-agent systems dominate. 2. AGI predictions for 2026. 3. Economic shifts towards automation."
        elif "Draft" in step_name:
            return "Title: The Future of AI in 2026\n\nBy 2026, AI has evolved beyond simple chatbots into proactive, multi-agent orchestrations. 'Agentic workflows' have replaced conversational interfaces. Systems are utilizing independent Planner, Executor, and Reviewer agents to complete multi-step objectives autonomously, fundamentally changing how we approach software development and daily productivity."
        elif "Format" in step_name:
            return "# The Future of AI in 2026\n\n> *By 2026, AI has evolved beyond simple chatbots into proactive, multi-agent orchestrations...*\n\n**Agentic workflows** have replaced conversational interfaces. Systems are utilizing independent `Planner`, `Executor`, and `Reviewer` agents to complete multi-step objectives autonomously, fundamentally changing how we approach software development and daily productivity."
        return f"Completed '{step_name}' successfully."
    elif "reviewer" in system_prompt.lower():
        # Mock reviewer approving the content
        return json.dumps({
            "approved": True,
            "feedback": "The final output is well-structured and meets the objective."
        })
    return "Generic response."

# --- Agents ---

def planner_agent(objective: str) -> list:
    """Breaks down the overarching objective into a list of actionable steps."""
    system_prompt = (
        "You are a Planner Agent. Your job is to break down the user's objective into a "
        "clear, sequential list of steps. Return ONLY a JSON object with a 'steps' array of strings."
    )
    user_prompt = f"Objective: {objective}"
    
    print("\n" + "="*50)
    print(f"🧠 PLANNER AGENT is creating a plan for:\n   '{objective}'")
    
    response = call_llm(system_prompt, user_prompt)
    try:
        data = json.loads(response)
        steps = data.get("steps", [])
        print(f"\n📋 Planner created {len(steps)} steps:")
        for i, step in enumerate(steps, 1):
            print(f"  {i}. {step}")
        return steps
    except Exception:
        print("⚠️ Planner failed to return valid JSON.")
        return [objective]

def executor_agent(step: str, context: str) -> str:
    """Executes a single step given the current context."""
    system_prompt = (
        "You are an Executor Agent. Your job is to execute the given step to the best of your ability. "
        "Use the provided context if necessary. Return the result of your execution."
    )
    user_prompt = f"Step to execute: {step}\nContext so far: {context}"
    
    print(f"\n⚙️ EXECUTOR AGENT is working on:\n   '{step}'")
    result = call_llm(system_prompt, user_prompt)
    print(f"✅ Executor Result: {result}")
    return result

def reviewer_agent(objective: str, final_output: str) -> dict:
    """Reviews the final output against the original objective."""
    system_prompt = (
        "You are a Reviewer Agent. Your job is to evaluate if the final output meets the original objective. "
        "Return a JSON object with 'approved' (boolean) and 'feedback' (string)."
    )
    user_prompt = f"Objective: {objective}\nFinal Output: {final_output}"
    
    print("\n🧐 REVIEWER AGENT is evaluating the final output...")
    response = call_llm(system_prompt, user_prompt)
    try:
        data = json.loads(response)
        approved = data.get("approved", False)
        feedback = data.get("feedback", "No feedback provided.")
        print(f"📝 Review Status: {'PASSED' if approved else 'FAILED'}")
        print(f"💡 Reviewer Feedback: {feedback}")
        return {"approved": approved, "feedback": feedback}
    except Exception:
        print("⚠️ Reviewer failed to return valid JSON.")
        return {"approved": False, "feedback": "Parse failed."}

# --- Orchestrator ---

def run_multi_agent_system(objective: str, max_iterations: int = 3):
    """Main AutoGPT-style loop connecting Planner, Executor, and Reviewer."""
    print("🚀 Starting Multi-Agent System...")
    
    iteration = 0
    final_output = ""
    
    while iteration < max_iterations:
        print(f"\n{'='*20} Iteration {iteration + 1} {'='*20}")
        
        # 1. Plan
        steps = planner_agent(objective)
        
        # 2. Execute
        context = ""
        for step in steps:
            time.sleep(1) # Pacing outputs for readability
            result = executor_agent(step, context)
            context += f"Step: {step}\nResult: {result}\n\n"
        
        final_output = context
        
        # 3. Review
        time.sleep(1)
        review = reviewer_agent(objective, final_output)
        
        if review.get("approved"):
            print("\n🎉 Output approved by Reviewer! Task complete.")
            break
        else:
            print("\n🔄 Output rejected. Refining objective based on feedback...")
            objective = f"Original Objective: {objective}\nFeedback to address: {review['feedback']}"
            iteration += 1

    if iteration == max_iterations:
        print("\n⚠️ Reached maximum iterations without Reviewer approval.")
        
    print("\n" + "="*50)
    print("🏆 FINAL CONSOLIDATED OUTPUT:")
    print("="*50)
    print(final_output.strip())
    print("="*50)

if __name__ == "__main__":
    # Test the system with a sample objective
    print("This script demonstrates a Multi-Agent AI system with Planner, Executor, and Reviewer Roles.")
    print("It uses a Mock API by default so you can see the flow before adding your real API key.\n")
    test_objective = "Write a comprehensive blog post about the future of AI in 2026."
    run_multi_agent_system(test_objective)
