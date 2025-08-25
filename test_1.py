import os
import ast
from pathlib import Path
from transformers import pipeline
from transformers import AutoTokenizer, pipeline
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline


model_name = "Salesforce/codet5-base"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)


summarizer = pipeline("summarization", model=model, tokenizer=tokenizer)
def extract_doc_comments(file_path):
    
    docs = []
    with open(file_path, "r", encoding="utf-8") as f:
        for i, line in enumerate(f, start=1):
            if "#/// DOC:" in line:
                docs.append((i, line.strip().replace("/// DOC:", "").strip()))
    return docs

def summarize_function(code_snippet):
    
    try:
        input_length = len(tokenizer.encode(code_snippet, truncation=True))
        print(input_length)
        summary = summarizer(code_snippet, max_length=input_length, min_length=10, do_sample=False)
        return summary[0]['summary_text']
    except Exception as e:
        return f"[Summary Error: {e}]"

def extract_functions(file_path):
   
    summaries = []
    with open(file_path, "r", encoding="utf-8") as f:
        source = f.read()

    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            name = node.name
            start_line = node.lineno
            code_snippet = ast.get_source_segment(source, node)
            summary = summarize_function(code_snippet)
            summaries.append((name, start_line, summary))
    return summaries

def generate_markdown(file_path, output_dir="/Users/ishwarya/Desktop/it1/outputs"):
   
    Path(output_dir).mkdir(exist_ok=True)
    file_name = os.path.basename(file_path).replace(".py", ".md").replace("example","example_t5")
    md_path = os.path.join(output_dir, file_name)

    docs = extract_doc_comments(file_path)
    funcs = extract_functions(file_path)

    with open(md_path, "w", encoding="utf-8") as md:
        md.write(f"# Documentation for {os.path.basename(file_path)}\n\n")

        if docs:
            md.write("## Inline Documentation\n")
            for line, comment in docs:
                md.write(f"- Line {line}: {comment}\n")
            md.write("\n")

        if funcs:
            md.write("## Functions and Classes\n")
            for name, line, summary in funcs:
                md.write(f"### {name} (line {line})\n")
                md.write(f"{summary}\n\n")

    print(f"Documentation generated at {md_path}")


if __name__ == "__main__":
    source_file = "/Users/ishwarya/Desktop/it1/example.py" 
    generate_markdown(source_file)
