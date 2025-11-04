"""
Create sample data for RAG system
"""
import os
import json
from dotenv import load_dotenv

load_dotenv()

def create_sample_data():
    """Create sample articles for testing"""
    
    sample_articles = [
        {
            'title': 'Artificial Intelligence',
            'url': 'https://en.wikipedia.org/wiki/Artificial_intelligence',
            'raw_text': '''Artificial intelligence (AI) is intelligence demonstrated by machines, in contrast to the natural intelligence displayed by humans and animals. Leading AI textbooks define the field as the study of "intelligent agents": any device that perceives its environment and takes actions that maximize its chance of successfully achieving its goals. Colloquially, the term "artificial intelligence" is often used to describe machines that mimic "cognitive" functions that humans associate with the human mind, such as "learning" and "problem solving". AI research has been highly successful in developing effective techniques for solving a wide range of problems, from game playing to medical diagnosis. However, some observers argue that machines exhibiting truly intelligent behavior is still some way off. The traditional problems (or goals) of AI research include reasoning, knowledge representation, planning, learning, natural language processing, perception, and the ability to move and manipulate objects.''',
            'keyword': 'Artificial Intelligence'
        },
        {
            'title': 'Machine Learning',
            'url': 'https://en.wikipedia.org/wiki/Machine_learning',
            'raw_text': '''Machine learning (ML) is a field of inquiry devoted to understanding and building methods that "learn", that is, methods that leverage data to improve performance on some set of tasks. It is seen as a part of artificial intelligence. Machine learning algorithms build a model based on training data in order to make predictions or decisions without being explicitly programmed to do so. Machine learning algorithms are used in a wide variety of applications, such as in medicine, email filtering, speech recognition, and computer vision, where it is difficult or unfeasible to develop conventional algorithms to perform the needed tasks. A subset of machine learning is closely related to computational statistics, which focuses on making predictions using computers; but not all machine learning is statistical learning.''',
            'keyword': 'Machine Learning'
        },
        {
            'title': 'Deep Learning',
            'url': 'https://en.wikipedia.org/wiki/Deep_learning',
            'raw_text': '''Deep learning (also known as deep structured learning) is part of a broader family of machine learning methods based on artificial neural networks with representation learning. Learning can be supervised, semi-supervised or unsupervised. Deep-learning architectures such as deep neural networks, deep belief networks, deep reinforcement learning, recurrent neural networks, convolutional neural networks and Transformers have been applied to fields including computer vision, speech recognition, natural language processing, machine translation, bioinformatics, drug design, medical image analysis, climate science, material inspection and board game programs, where they have produced results comparable to and in some cases surpassing human expert performance.''',
            'keyword': 'Deep Learning'
        },
        {
            'title': 'Neural Network',
            'url': 'https://en.wikipedia.org/wiki/Neural_network',
            'raw_text': '''A neural network is a network or circuit of biological neurons, or, in a modern sense, an artificial neural network, composed of artificial neurons or nodes. Thus, a neural network is either a biological neural network, made up of biological neurons, or an artificial neural network, used for solving artificial intelligence (AI) problems. The connections of the biological neuron are modeled in artificial neural networks as weights between nodes. A positive weight reflects an excitatory connection, while negative values mean inhibitory connections. All inputs are modified by a weight and summed. This activity is referred to as a linear combination. Finally, an activation function controls the amplitude of the output.''',
            'keyword': 'Neural Networks'
        },
        {
            'title': 'Python Programming',
            'url': 'https://en.wikipedia.org/wiki/Python_(programming_language)',
            'raw_text': '''Python is a high-level, general-purpose programming language. Its design philosophy emphasizes code readability with the use of significant indentation. Python is dynamically typed and garbage-collected. It supports multiple programming paradigms, including structured (particularly procedural), object-oriented and functional programming. Python is often described as a "batteries included" language due to its comprehensive standard library. Python was conceived in the late 1980s by Guido van Rossum at Centrum Wiskunde & Informatica (CWI) in the Netherlands as a successor to the ABC programming language, which was inspired by SETL, capable of exception handling and interfacing with the Amoeba operating system.''',
            'keyword': 'Python Programming'
        }
    ]
    
    # Create datasets directory
    dataset_folder = os.getenv("DATASET_STORAGE_FOLDER", "datasets/")
    if not os.path.exists(dataset_folder):
        os.makedirs(dataset_folder)
    
    # Save articles as JSON lines
    output_file = os.path.join(dataset_folder, "data.txt")
    with open(output_file, 'w', encoding='utf-8') as f:
        for article in sample_articles:
            f.write(json.dumps(article) + '\n')
    
    print(f"Created {len(sample_articles)} sample articles and saved to {output_file}")
    
    for article in sample_articles:
        print(f"  - {article['title']}")

if __name__ == "__main__":
    create_sample_data()