import os
import sys
import calculator_agent

from calculator_agent import calculate
from dotenv import load_dotenv
from nat.builder.framework_enum import LLMFrameworkEnum


load_dotenv()

print("API key set:", "Yes" if os.getenv('NVIDIA_API_KEY') else "No")

## ------------------------------------------------------ ##
sys.path.append('calculator_agent')

## ------------------------------------------------------ ##
print(calculator_agent.__doc__)

## ------------------------------------------------------ ##
complex_question = """\
                    A country's emissions were 1,200 Mt in 2015. They reduced emissions by \
                    2.5% annually until 2020, then accelerated reductions to 4% annually. \
                    What are the emissions in 2025?"""

## ------------------------------------------------------ ##
result = calculate(complex_question)
print(f"\nFinal Answer: {result['explanation']}")

## ------------------------------------------------------ ##
complex_nat_question = """\
                        Get the temperature statistics for India and find its trend per decade. \
                        If India's temperature continues to increase at this rate, what will \
                        the temperature be in 2050?"""

## ------------------------------------------------------ ##
@register_function(config_type = CalculatorAgentConfig,
                   framework_wrappers = [LLMFrameworkEnum.LANGCHAIN])
async def calculator_agent_tool(config: CalculatorAgentConfig, builder: Builder):
    llm = await builder.get_llm("calculator_llm", wrapper_type = LLMFrameworkEnum.LANGCHAIN)

    calculator_agent = create_calculator_agent(llm)

    async def _wrapper(question: str) -> str:
        result = calculate_with_agent(question, calculator_agent)

        response = {"calculation_steps" : result["steps"],
                    "final_result" : result["final_result"],
                    "explanation" : result["explanation"]
                    }

        return json.dumps(response, indent = 2)

    yield FunctionInfo.from_fn(_wrapper, input_schema = CalculatorInput,
                                description = ("Calculates compound growth rates, percentage "
                                                "changes, weighted averages, projections, and "
                                                "multi-step calculations. Shows all calculation "
                                                "steps. Does not have access to climate data. "
                                                "If calculations need to be performed on climate "
                                                "data, be sure to acquire that data with other "
                                                "tools before including it in the input question "
                                                "to this tool.")
                            )
