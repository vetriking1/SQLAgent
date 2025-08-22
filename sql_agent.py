from langchain.prompts import PromptTemplate
from langchain.chains.llm import LLMChain
from connecter import get_table_info,query_exec,get_available_table_names
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from typing_extensions import List
from langchain.chat_models import init_chat_model
llm = init_chat_model(model="gemma3:1b", model_provider="ollama")

schemas = [
    ResponseSchema(name="query",description="The MySql Query")
]

parser = StructuredOutputParser.from_response_schemas(response_schemas=schemas)

prompt = PromptTemplate(
    input_variables=['query_content','table_info','table'],
    template=""" 
    you are a expert in the My SQL Query Writing
    you are task it to write MySQL query for {query_content} for the given table {table}
    the {table} table info is use tha table names exactly as given :
    {table_info}
    output format is : 
    {format}
    """,
    partial_variables={'format':parser.get_format_instructions()}
)
multi_table_prompt = PromptTemplate(
    input_variables=['query_content','tables_info','tables'],
    template=""" 
    you are a expert in the My SQL Query Writing and Handling multiple Tables In the Database
    you are task it to write MySQL query for {query_content} for the given tables:
    {tables}
    the {tables} tables info is use tha table and columns names exactly as given :
    {tables_info}
    output format is : 
    {format}
    """,
    partial_variables={'format':parser.get_format_instructions()}
)

chain  = LLMChain(
    llm=llm,
    prompt=prompt,
)
multi_table_chain  = LLMChain(
    llm=llm,
    prompt=multi_table_prompt,
)

def generate_query(query_content:str,table="diabetes")->List[str]:
    result = chain.run({'table_info':get_table_info(table),'query_content':query_content,'table':table})
    query = parser.parse(result)['query']
    result = "```sql \n" + parser.parse(result)['query'] + "\n ```"
    return result,query

def generate_query_multi_table(query_content:str,table:List[str])->List[str]:
    result = multi_table_chain.run({'tables_info':[get_table_info(table) for table in get_available_table_names()],'query_content':query_content,'tables':get_available_table_names()})
    query = parser.parse(result)['query']
    result = "```sql \n" + parser.parse(result)['query'] + "\n ```"
    return result,query

if __name__ == "__main__":
    query = 'get the max age from table'
    query_res = query_exec(generate_query(query)[1])
    print("query".center(80,"-"))
    print(query)
    print("result".center(80,"-"))
    print(query_res)