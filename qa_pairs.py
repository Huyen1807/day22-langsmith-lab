"""
50 QA pairs for RAG pipeline evaluation
Domain: AI & LLM Development (based on knowledge_base.txt)
"""

QA_PAIRS = [
    # 1. Machine Learning & Deep Learning Foundations (Questions 1-10)
    {
        "question": "What are the three main types of machine learning?",
        "ground_truth": "The three main types are: Supervised Learning (learning from labeled data), Unsupervised Learning (finding patterns in unlabeled data), and Reinforcement Learning (learning through trial and error with rewards)."
    },
    {
        "question": "Define overfitting and explain why it's a problem.",
        "ground_truth": "Overfitting occurs when a model learns the details and noise in the training data too well, leading to poor performance on new data. It happens when the model becomes too complex relative to the amount of training data available."
    },
    {
        "question": "What is the bias-variance tradeoff in machine learning?",
        "ground_truth": "Bias is error from oversimplified assumptions, while variance is error from sensitivity to small fluctuations in data. The goal is to find a balance that minimizes total error."
    },
    {
        "question": "Explain regularization and give examples of techniques.",
        "ground_truth": "Regularization is a technique to prevent overfitting by adding a penalty term to the loss function based on weight magnitude. Examples include L1 (Lasso) and L2 (Ridge) regularization."
    },
    {
        "question": "What is cross-validation and why is it important?",
        "ground_truth": "Cross-validation is a method to evaluate model performance by splitting data into multiple folds, training on some folds and testing on others. It ensures model generalization and provides more reliable performance estimates."
    },
    {
        "question": "Explain the backpropagation algorithm.",
        "ground_truth": "Backpropagation is an algorithm that computes gradients of the loss function with respect to each weight in a neural network by propagating errors backward, allowing weights to be updated for model optimization."
    },
    {
        "question": "What is CNN and what are they primarily used for?",
        "ground_truth": "CNN (Convolutional Neural Networks) are primarily used for image processing and pattern recognition. They use convolutional layers to extract spatial features from images efficiently."
    },
    {
        "question": "How do LSTM networks solve the vanishing gradient problem?",
        "ground_truth": "LSTM (Long Short-Term Memory) networks use gates (input, forget, output) that allow important information to be preserved over long sequences, solving the vanishing gradient problem that affects standard RNNs."
    },
    {
        "question": "Name three common activation functions and their purposes.",
        "ground_truth": "ReLU removes negative values, Sigmoid/Softmax creates probabilities, and Tanh squashes values to [-1,1]. ReLU is for hidden layers, while Sigmoid/Softmax are typically used for output layers."
    },
    {
        "question": "What is the purpose of pooling layers in CNNs?",
        "ground_truth": "Pooling layers (like Max Pooling) reduce data dimensionality through downsampling, decrease computational cost, and extract the most important features."
    },
    
    # 2. NLP & Transformer Architectures (Questions 11-20)
    {
        "question": "What is the Transformer architecture and what was its key innovation?",
        "ground_truth": "The Transformer architecture is entirely based on the attention mechanism, eliminating recurrence (RNNs). This key innovation allows parallel computation and better handling of long-range dependencies."
    },
    {
        "question": "Explain what word embeddings are and their significance.",
        "ground_truth": "Word embeddings represent words as vectors in high-dimensional space where semantically similar words are positioned close together. They enable neural networks to understand word relationships and meanings."
    },
    {
        "question": "What is transfer learning in NLP?",
        "ground_truth": "Transfer learning in NLP involves taking a pre-trained model on large datasets (like BERT) and fine-tuning it for a specific downstream task, leveraging knowledge learned from massive amounts of text."
    },
    {
        "question": "How does self-attention mechanism work?",
        "ground_truth": "Self-attention allows a model to examine different words in the same sentence to better understand the context of the current word, enabling the model to capture relationships between words regardless of their distance."
    },
    {
        "question": "What is the difference between BERT and GPT architectures?",
        "ground_truth": "BERT is an encoder-only model that understands bidirectional context, while GPT is a decoder-only model that generates text autoregressively (predicting one token at a time)."
    },
    {
        "question": "What is instruction tuning and why is it important for LLMs?",
        "ground_truth": "Instruction tuning is the process of fine-tuning LLMs on (instruction, response) pairs to teach models how to follow user requests accurately. It's important for making models more useful and aligned with user intentions."
    },
    {
        "question": "Explain RLHF and its role in LLM training.",
        "ground_truth": "RLHF (Reinforcement Learning from Human Feedback) uses human feedback to train a reward model, which then trains the LLM to generate safer and more helpful responses. It helps align LLMs with human values and preferences."
    },
    {
        "question": "What is Chain-of-Thought prompting?",
        "ground_truth": "Chain-of-Thought (CoT) is a prompting technique that asks the model to explain its reasoning step-by-step before providing the final answer, often improving accuracy on complex reasoning tasks."
    },
    {
        "question": "How is GPT trained?",
        "ground_truth": "GPT models are pre-trained on large-scale text corpora using the next token prediction task. The model learns to predict the next token given previous tokens, enabling it to generate coherent text."
    },
    {
        "question": "What is the context length of GPT-4 and why does it matter?",
        "ground_truth": "GPT-4's context window allows processing large amounts of tokens in a single call (8k, 32k, or up to 128k with GPT-4 Turbo). Larger context windows enable better handling of longer documents and conversations."
    },
    
    # 3. RAG & Vector Databases (Questions 21-30)
    {
        "question": "What is RAG and how does it improve LLM responses?",
        "ground_truth": "RAG (Retrieval-Augmented Generation) combines retrieving external data from a Vector DB with LLM generation. This provides more accurate, up-to-date answers grounded in specific documents."
    },
    {
        "question": "List the main components of a RAG pipeline.",
        "ground_truth": "The main components are: Ingestion (loading data), Chunking (dividing into smaller pieces), Embedding (converting to vectors), Retrieval (fetching relevant chunks), and Generation (creating responses)."
    },
    {
        "question": "What is dense retrieval and how is it different from sparse retrieval?",
        "ground_truth": "Dense retrieval uses vector embeddings to find semantically similar content, while sparse retrieval uses exact keyword matching. Dense retrieval is more effective for capturing meaning beyond literal matches."
    },
    {
        "question": "Why is chunking strategy important in RAG systems?",
        "ground_truth": "Chunking strategy is crucial because it affects whether data fits within LLM context windows and impacts retrieval accuracy. Poor chunking can lead to fragmented information that doesn't provide complete answers."
    },
    {
        "question": "What are vector databases and give examples.",
        "ground_truth": "Vector databases are specialized systems designed to store and search vectors efficiently (e.g., Pinecone, Weaviate, Milvus). They enable fast semantic search for RAG systems."
    },
    {
        "question": "What is FAISS and what problem does it solve?",
        "ground_truth": "FAISS is a library by Meta for similarity search and clustering of vectors. It solves the problem of efficiently finding similar vectors in high-dimensional spaces, even with billions of vectors."
    },
    {
        "question": "Explain the HNSW algorithm and its advantages.",
        "ground_truth": "HNSW (Hierarchical Navigable Small World) is a graph-based algorithm for nearest neighbor search. It provides very fast approximate nearest neighbor search in vector space with logarithmic time complexity."
    },
    {
        "question": "What is hybrid search in RAG systems?",
        "ground_truth": "Hybrid search combines vector-based semantic search with traditional keyword-based search (BM25). It leverages the strengths of both methods to achieve more optimal retrieval results."
    },
    {
        "question": "How do text embeddings work semantically?",
        "ground_truth": "Text embeddings convert text into coordinate vectors such that semantically similar concepts are positioned close together in vector space, allowing semantic similarity to be measured mathematically."
    },
    {
        "question": "What is the relationship between embeddings and semantic meaning?",
        "ground_truth": "Embeddings capture semantic meaning by placing related words and concepts near each other in vector space. The distance between embeddings reflects semantic similarity between texts."
    },
    
    # 4. LangChain & LangSmith Ecosystem (Questions 31-40)
    {
        "question": "What is LangChain and what problems does it solve?",
        "ground_truth": "LangChain is an open-source framework that simplifies building LLM applications by providing abstractions for connecting components (Chains, Agents, Memory) and managing complex LLM workflows."
    },
    {
        "question": "Explain LCEL (LangChain Expression Language).",
        "ground_truth": "LCEL is a declarative way to write code in LangChain that makes it easy to create and customize chains. It provides a clean syntax for composing complex chains from simpler components."
    },
    {
        "question": "What is LangGraph and how does it extend LangChain?",
        "ground_truth": "LangGraph is an extension of LangChain for building graph-based AI applications with state and loops. It enables creating stateful agents and complex workflows that can branch and iterate."
    },
    {
        "question": "What types of memory does LangChain support?",
        "ground_truth": "LangChain supports ConversationBufferMemory (stores all history), ConversationSummaryMemory (stores summarized history), and other types. Different memory types suit different use cases."
    },
    {
        "question": "What are retrievers in LangChain?",
        "ground_truth": "Retrievers are components in LangChain responsible for fetching data from sources (like VectorStores) to support RAG pipelines. They serve as the retrieval interface in LangChain's abstraction."
    },
    {
        "question": "What is LangSmith and what is its primary purpose?",
        "ground_truth": "LangSmith is a platform for testing, debugging, and monitoring LLM applications. It provides tools to trace, analyze, and improve LLM application performance."
    },
    {
        "question": "What are traces in LangSmith?",
        "ground_truth": "Traces in LangSmith record detailed execution steps of chains, including inputs, outputs, timing, and token consumption. They enable visibility into how LLM applications behave."
    },
    {
        "question": "What is Prompt Hub in LangSmith?",
        "ground_truth": "Prompt Hub is a centralized repository for storing, versioning, and sharing prompts. It enables teams to manage prompt versions and track changes over time."
    },
    {
        "question": "How does LangSmith support production monitoring?",
        "ground_truth": "LangSmith provides dashboards to monitor performance, costs, and errors of LLM applications in production, enabling teams to track metrics and identify issues in real-time."
    },
    {
        "question": "What are datasets in LangSmith used for?",
        "ground_truth": "Datasets in LangSmith are used for running automated evaluations (evals) to ensure model quality and consistency. They enable systematic testing of LLM applications."
    },
    
    # 5. Evaluation & AI Safety (Questions 41-50)
    {
        "question": "What is RAGAS and why is it useful?",
        "ground_truth": "RAGAS is a framework for evaluating RAG systems without requiring human-written ground truth. It uses LLMs themselves to assess answer quality based on faithfulness, relevancy, and context recall."
    },
    {
        "question": "Explain the 'faithfulness' metric in RAGAS.",
        "ground_truth": "Faithfulness in RAGAS measures whether answers are grounded in the retrieved context rather than hallucinated. It ensures the model actually uses the provided information."
    },
    {
        "question": "What does 'answer relevancy' measure in RAGAS?",
        "ground_truth": "Answer relevancy in RAGAS measures whether the generated answer actually addresses the user's question. It ensures responses are on-topic and relevant."
    },
    {
        "question": "What is 'context recall' in RAGAS evaluation?",
        "ground_truth": "Context recall in RAGAS checks whether retrieved documents contain the necessary information to answer the question. It measures retrieval quality."
    },
    {
        "question": "What are the typical inputs to RAGAS evaluation?",
        "ground_truth": "RAGAS typically requires four components: Question, Contexts (retrieved documents), Answer (generated response), and optionally Ground Truth for additional metrics."
    },
    {
        "question": "What is Guardrails AI?",
        "ground_truth": "Guardrails AI is a library that validates and controls LLM outputs to ensure they follow desired structures and don't contain harmful content. It adds safety constraints to LLM applications."
    },
    {
        "question": "What is PII and why is it important to detect it?",
        "ground_truth": "PII (Personally Identifiable Information) is data that identifies individuals. Detecting and redacting PII in LLM responses is crucial for protecting user privacy and ensuring regulatory compliance."
    },
    {
        "question": "What is structured output validation?",
        "ground_truth": "Structured output validation ensures LLMs return outputs in the correct format (e.g., JSON). This enables downstream systems to reliably parse and process LLM responses."
    },
    {
        "question": "Explain Constitutional AI approach to AI safety.",
        "ground_truth": "Constitutional AI trains models based on a set of principles (constitution). The model learns to self-correct and align its behavior with these principles to ensure safe and beneficial outputs."
    },
    {
        "question": "What are the main AI safety concerns?",
        "ground_truth": "Main concerns include: bias (unfair treatment), harmful content generation, jailbreaking (circumventing safety measures), and information disclosure. These require ongoing monitoring and mitigation."
    },
]

def get_all_qa_pairs():
    """Get all 50 QA pairs."""
    return QA_PAIRS

def get_questions():
    """Get all questions."""
    return [pair["question"] for pair in QA_PAIRS]

def get_answers():
    """Get all ground truth answers."""
    return [pair["ground_truth"] for pair in QA_PAIRS]

def get_qa_dict():
    """Get QA pairs as a dictionary mapping questions to answers."""
    return {pair["question"]: pair["ground_truth"] for pair in QA_PAIRS}

if __name__ == "__main__":
    # Display summary
    print(f"Total QA pairs: {len(QA_PAIRS)}")
    print("\nFirst 5 QA pairs:")
    for i, pair in enumerate(QA_PAIRS[:5], 1):
        print(f"\n{i}. Q: {pair['question']}")
        print(f"   A: {pair['ground_truth'][:100]}...")
