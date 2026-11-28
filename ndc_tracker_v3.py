# ====================================================================
# NDC GEOPOLITICAL TRACKER: VISUAL ANALYTICS MODULE (v3.2)
# Objective: Fill in the 3 blanks to generate a defense efficiency chart
# ====================================================================

import pandas as pd
import matplotlib.pyplot as plt

print("🛡️ COMPILING ECOWAS GEOPOLITICAL DATA & RENDERING CHART...\n")

# 1. ECOWAS SECURITY DATASET
ecowas_data = [
    {"country": "Nigeria", "budget_millions": 2500, "threat_level": 8.5},
    {"country": "Ghana",   "budget_millions": 350,  "threat_level": 4.0},
    {"country": "Benin",   "budget_millions": 85,   "threat_level": 1.2},
    {"country": "Niger",   "budget_millions": 210,  "threat_level": 7.8}
]

df_ndc = pd.DataFrame(ecowas_data)

# Calculate the Defense Optimization Index (DOI)
df_ndc['doi_score'] = round(df_ndc['budget_millions'] / df_ndc['threat_level'], 2)

# 2. RENDERING THE VISUAL BAR CHART
plt.figure(figsize=(9, 5))

# BLANK 1: Type the column name for the X-axis inside the quotes (Hint: 'country')
# BLANK 2: Type the column name for the Y-axis inside the quotes (Hint: 'doi_score')
plt.bar(df_ndc['country'], df_ndc['doi_score'], color=['#1B4F72', '#2874A6', '#F39C12', '#C0392B'])

plt.title('ECOWAS Defense Optimization Index (Budget vs. Threat Vector)', fontsize=13, fontweight='bold')
plt.xlabel('ECOWAS Member State', fontsize=11)
plt.ylabel('Defense Optimization Score (DOI)', fontsize=11)
plt.grid(axis='y', linestyle='--', alpha=0.5)

# BLANK 3: Type the command that displays the chart on screen (Hint: plt.show())
plt.show()
