import json
import os

from dotenv import load_dotenv


load_dotenv()

print("API key set:", "Yes" if os.getenv('NVIDIA_API_KEY') else "No")

## ------------------------------------------------------ ##
temps = [7.994166666666666, 7.631666666666667, 4.766666666666667]
average = sum(temps) / len(temps)
print(f"\nAverage temperature for Austria in 1980: {average:.2f}°C")

## ------------------------------------------------------ ##
with open('climate_analyzer/.tmp/nat/climate_analyzer/eval/simple_test/answer_accuracy_output.json',
            'r') as f:
    answer_accuracy_data = json.load(f)

## ------------------------------------------------------ ##
print(f"📊 Evaluation Results")
print(f"=" * 50)
print(f"Average Score: {answer_accuracy_data['average_score']} / 1.0")
print()

for item in answer_accuracy_data['eval_output_items']:
    r = item['reasoning']
    print(f"❓ {r['user_input']}")
    print(f"✅ Expected: {r['reference']}")
    print(f"❌ Got: {r['response']}")
    print(f"📈 Score: {item['score']}")
    print()

## ------------------------------------------------------ ##
# Extract the reasoning steps
item = answer_accuracy_data['eval_output_items'][0]
contexts = item['reasoning']['retrieved_contexts']

print("🤖 AGENT'S DECISION PROCESS")
print("=" * 60)
print(f"Question: {item['reasoning']['user_input']}")
print(f"Expected: {item['reasoning']['reference']}")
print("=" * 60)
print()

# Parse each step
for i, context in enumerate(contexts):
    if context.startswith('**Step'):
        lines = context.strip().split('\n')
        step_header = lines[0]

        print(f"{step_header}")

        if 'Thought:' in context:
            thought_start = context.find('Thought:') + 8
            thought_end = context.find('\n\nAction:') if '\n\nAction:' in context else len(context)
            thought = context[thought_start : thought_end].strip()
            print(f"💭 Thought: {thought}")

        if 'Action:' in context and 'Action Input:' in context:
            action_start = context.find('Action:') + 7
            action_end = context.find('\nAction Input:')
            action = context[action_start : action_end].strip()

            input_start = context.find('Action Input:') + 13
            input_end = context.find('\n\n', input_start) \
                                    if '\n\n' in context[input_start : ] else len(context)
            action_input = context[input_start : input_end].strip()

            print(f"🛠️  Tool: {action}")
            print(f"📥 Input: {action_input}")

        if i + 1 < len(contexts) and contexts[i + 1].startswith('{'):
            print(f"📤 Response: {contexts[i + 1][ : 100]}..." \
                    if len(contexts[i + 1]) > 100 else f"📤 Response: {contexts[i + 1]}")

        if 'Final Answer:' in context:
            answer_start = context.find('Final Answer:') + 13
            final_answer = context[answer_start : ].strip()
            print(f"✅ Final Answer: {final_answer}")

        print()

print("\n" + "=" * 60)
print(f"❌ Actual answer given: {item['reasoning']['response']}")
print(f"📊 Score: {item['score']}")

## ------------------------------------------------------ ##
with open('climate_analyzer/.tmp/nat/climate_analyzer/eval/fixed_test/answer_accuracy_output.json',
            'r') as f:
    answer_accuracy_data = json.load(f)

## ------------------------------------------------------ ##
print(f"📊 Evaluation Results")
print(f"=" * 50)
print(f"Average Score: {answer_accuracy_data['average_score']} / 1.0")
print()

for item in answer_accuracy_data['eval_output_items']:
    r = item['reasoning']
    print(f"❓ {r['user_input']}")
    print(f"✅ Expected: {r['reference']}")
    print(f"❌ Got: {r['response']}")
    print(f"📈 Score: {item['score']}")
    print()
