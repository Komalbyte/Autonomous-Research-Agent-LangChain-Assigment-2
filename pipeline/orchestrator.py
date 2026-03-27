"""Orchestrator — coordinates multi-step research using LangChain."""

from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate

from pipeline.config import (
    API_KEY,
    API_BASE,
    LLM_MODEL,
    LLM_TEMPERATURE,
    LLM_MAX_TOKENS,
    MAX_STEPS,
    TIMEOUT_SECONDS,
    validate_config,
)
from data_sources.web_lookup import web_lookup
from data_sources.encyclopedia import wiki_lookup


SYSTEM_PROMPT = """You are a senior research analyst. You conduct thorough investigations on any given subject by systematically gathering information from available sources and producing a detailed analytical summary.

Available sources:

{tools}

Follow this interaction pattern:

Question: the research topic to investigate
Thought: assess what information is still needed
Action: select one of [{tool_names}]
Action Input: the query to execute
Observation: the result returned
... (repeat the Thought/Action/Action Input/Observation cycle as needed)
Thought: I have gathered sufficient information to produce a comprehensive analysis
Final Answer: the complete research analysis

RESEARCH STRATEGY:
1. Begin with web_lookup for current developments, data points, and recent news.
2. Use wiki_lookup to establish foundational context, terminology, and historical background.
3. Run multiple queries from different angles to build a well-rounded picture.
4. Cross-reference findings when possible for accuracy.
5. Organize your final analysis into clearly labeled sections: Introduction, Key Findings, Challenges, Future Scope, and Conclusion.

Begin!

Question: {input}
Thought: {agent_scratchpad}"""


def _build_llm() -> ChatOpenAI:
    """Instantiate the language model client."""
    return ChatOpenAI(
        model=LLM_MODEL,
        openai_api_key=API_KEY,
        openai_api_base=API_BASE,
        temperature=LLM_TEMPERATURE,
        max_tokens=LLM_MAX_TOKENS,
        default_headers={
            "HTTP-Referer": "https://github.com/research-pipeline",
            "X-Title": "Research Pipeline",
        },
    )


def _build_executor() -> AgentExecutor:
    """Assemble the agent with its tools and configuration."""
    llm = _build_llm()
    tools = [web_lookup, wiki_lookup]

    prompt = PromptTemplate(
        input_variables=["input", "agent_scratchpad", "tools", "tool_names"],
        template=SYSTEM_PROMPT,
    )

    agent = create_react_agent(llm=llm, tools=tools, prompt=prompt)

    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True,
        max_iterations=MAX_STEPS,
        max_execution_time=TIMEOUT_SECONDS,
        return_intermediate_steps=False,
    )


def run_pipeline(subject: str) -> str:
    """Execute the full research pipeline for a given subject."""
    validate_config()

    executor = _build_executor()

    print(f"\n{'~' * 55}")
    print(f"  Pipeline running for: {subject}")
    print(f"{'~' * 55}\n")

    result = executor.invoke({"input": subject})
    return result.get("output", "Pipeline produced no output.")
