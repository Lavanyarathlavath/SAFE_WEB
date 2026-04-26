# 50 DISTINCT USER QUERIES - 25 AI + 25 NON-AI

# 25 DISTINCT AI QUERIES (Complex, research-oriented)
AI_QUERIES = [
    "What are the environmental impacts of climate change on ocean ecosystems?",
    "How does artificial intelligence affect job markets and employment trends?",
    "What are the health benefits of renewable energy compared to fossil fuels?",
    "Explain quantum computing applications in healthcare and medical research",
    "What are sustainable transportation solutions for urban cities?",
    "How does blockchain technology impact financial security and privacy?",
    "What are the ethical implications of gene editing in humans?",
    "How does social media influence mental health in teenagers?",
    "What are the economic effects of universal basic income?",
    "How does deforestation contribute to global biodiversity loss?",
    "What are the benefits and risks of nuclear energy?",
    "How does remote work affect productivity and work-life balance?",
    "What are the psychological effects of virtual reality on human behavior?",
    "How does income inequality impact social mobility?",
    "What are the environmental consequences of fast fashion industry?",
    "How does artificial intelligence bias affect decision-making systems?",
    "What are the health impacts of microplastics in food and water?",
    "How does urbanization affect wildlife habitats and migration patterns?",
    "What are the cognitive benefits of bilingualism in children?",
    "How does cryptocurrency mining impact energy consumption?",
    "What are the long-term effects of screen time on child development?",
    "How does ocean acidification affect marine food chains?",
    "What are the societal impacts of autonomous vehicles?",
    "How does air pollution affect respiratory health in urban areas?",
    "What are the economic benefits of investing in space exploration?"
]

# 25 DISTINCT NON-AI QUERIES (Simple, factual lookups)
NON_AI_QUERIES = [
    "weather today",
    "news headlines",
    "stock market today",
    "sports scores",
    "movie times near me",
    "pizza delivery",
    "gas prices",
    "time in New York",
    "currency converter",
    "flight status",
    "restaurant reservations",
    "hotel booking",
    "traffic update",
    "lottery numbers",
    "sunrise time",
    "tide schedule",
    "pollen count",
    "earthquake today",
    "power outage map",
    "school closings",
    "library hours",
    "post office hours",
    "pharmacy near me",
    "ATM locations",
    "bus schedule"
]

# Validation
assert len(AI_QUERIES) == 25, f"AI queries: {len(AI_QUERIES)}, expected 25"
assert len(NON_AI_QUERIES) == 25, f"Non-AI queries: {len(NON_AI_QUERIES)}, expected 25"
assert len(set(AI_QUERIES)) == 25, "AI queries must be unique"
assert len(set(NON_AI_QUERIES)) == 25, "Non-AI queries must be unique"

print("✅ 50 distinct queries validated")
print(f"   - 25 AI queries (complex)")
print(f"   - 25 Non-AI queries (simple)")
