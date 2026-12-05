import os
import pandas as pd

from datasets import Dataset
from dotenv import load_dotenv

from ragas import evaluate
from ragas.metrics import ( faithfulness, answer_relevancy, context_precision, context_recall )
from backend.hybrid_rag import Enterprise

load_dotenv()

dataset_path = os.path.join(
    os.path.dirname(__file__),
    "evaluation_dataset.csv"
)

df = pd.read_csv(dataset_path)

rag = Enterprise()

questions = []
answers = []
contexts = []
references = []

for index,row in df.iterrows():

    query = row["question"]
    reference = row["reference"]

    print(f"\n Evaluating question {index + 1}: {query}")

    result = rag.generate_answer(query)

    answer = result.get("answer" , "" )

    retrieved_contexts = [
        source["content"]
        for source in result.get("sources" , [] )
    ]

    questions.append(query)
    answers.append(answer)
    contexts.append(retrieved_contexts)
    references.append(reference)


ragas_dataset = Dataset.from_dict({

    "question": questions,
    "answer": answers,
    "contexts": contexts,
    "ground_truth": references

})

results = evaluate(

    dataset=ragas_dataset ,

    metrics=[ faithfulness , answer_relevancy , context_precision , context_recall ]


)

print("\n========== RAGAS EVALUATION ==========\n")

result_df = results.to_pandas()

output_path = os.path.join( os.path.dirname(__file__) , "ragas_results.csv" )

result_df.to_csv( output_path , index= False )

print("\n Evaluation Completed")

print(f"Results saved to: {output_path}")