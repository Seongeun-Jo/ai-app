from openai import OpenAI

# R F T C 를 지켜서 작성하면 결과가 좀더 예측가능하고 구체적으로 나온다 
# Role (역할)
# Format (형식)
# Task (해야할 일)
# Constraint(제약조건) or Context(문맥)

def table_definition_prompt(df):
    prompt = '''Given the following pandas dataframe definition,
            write queries based on the request
            \n### pandas dataframe, with its properties:

            #
            # df의 컬럼명({})
            #
            '''.format(",".join(str(x) for x in df.columns))

    return prompt


client = OpenAI(api_key=api_key)

response = client.responses.create(
    model="gpt-5-nano",
    input=[
            {"role": "system", "content": "You are an assistant that generates Pandas boolean indexing code based on the given df definition\
            and a natural language request. The answer should start with df and contains only code by one line, not any explanation or ``` for copy."},
            {"role": "user", "content": f"A query to answer: {table_definition_prompt(df) + input('질문을 입력하세요: ')}"}
        ]
)

print(f'{response.output_text}')
eval(response.output_text)