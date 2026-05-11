# Problem Statement: AI-Powered Restaurant Recommendation System (Zomato Use Case)

Build an AI-powered restaurant recommendation service inspired by Zomato. The system should combine structured restaurant data with a Large Language Model (LLM) to deliver personalized, explainable restaurant suggestions.

## Objective

Design and implement an application that can:

- Accept user preferences such as location, budget, cuisine, and minimum rating.
- Use a real-world restaurant dataset as the knowledge source.
- Leverage an LLM to generate personalized, natural-language recommendations.
- Present results in a clear and user-friendly format.

## System Workflow

### 1) Data Ingestion

- Load and preprocess the Zomato dataset from Hugging Face: [ManikaSaini/zomato-restaurant-recommendation](https://huggingface.co/datasets/ManikaSaini/zomato-restaurant-recommendation)
- Extract relevant attributes, including:
  - Restaurant name
  - Location
  - Cuisine
  - Estimated cost
  - Rating

### 2) User Input

Collect user preferences such as:

- **Location** (for example: Delhi, Bangalore)
- **Budget** (low, medium, high)
- **Preferred cuisine** (for example: Italian, Chinese)
- **Minimum rating**
- **Additional preferences** (for example: family-friendly, quick service)

### 3) Integration Layer

- Filter and structure restaurant records based on user preferences.
- Pass shortlisted, structured data into an LLM prompt.
- Design prompts that help the model reason, compare, and rank candidate restaurants.

### 4) Recommendation Engine

Use the LLM to:

- Rank suitable restaurants.
- Explain why each recommendation matches the user profile.
- Optionally provide a short summary of trade-offs across top choices.

### 5) Output Display

Present top recommendations in a user-friendly format with:

- **Restaurant name**
- **Cuisine**
- **Rating**
- **Estimated cost**
- **AI-generated explanation**
