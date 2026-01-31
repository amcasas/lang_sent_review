import pandas as pd
import os
from llama_index.core import VectorStoreIndex
from llama_index.core.schema import TextNode
from llama_index.core.vector_stores.types import MetadataFilters, ExactMatchFilter

def build_app_review_index(data_filename="GooglePlay_App_Data.csv"):
    base_dir = os.path.abspath(os.path.join(os.getcwd(), ".."))
    csv_path = os.path.join(base_dir, "data", data_filename)
    # limit for free tier of openai
    df = pd.read_csv(csv_path).head(100)

    nodes = []
    for _, row in df.iterrows():
        node = TextNode(
            text=str(row.get('review_description', '')),
            metadata={
                "rating": int(row.get('rating', 0)) if pd.notna(row.get('rating')) else 0,
                "thumbs_up": int(row.get('thumbs_up', 0)) if pd.notna(row.get('thumbs_up')) else 0,
                "has_response": pd.notna(row.get('developer_response')),
            }
        )
        nodes.append(node)
    return VectorStoreIndex(nodes)

def get_filtered_query_engine(index, rating=None):
    filters = []
    if rating:
        filters.append(ExactMatchFilter(key="rating", value=rating))
    
    return index.as_query_engine(
        filters=MetadataFilters(filters=filters) if filters else None
    )