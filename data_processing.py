import pandas as pd

def load_and_process(filepath):
    df = pd.read_csv(filepath)

    # ---- Engagement Index (0-100) ----
    cols = ["JobInvolvement", "JobSatisfaction", "EnvironmentSatisfaction", "RelationshipSatisfaction"]
    df["EngagementRaw"] = df[cols].mean(axis=1)
    df["EngagementIndex"] = ((df["EngagementRaw"] - 1) / 3 * 100).round(1)

    # ---- Burnout Risk Level (Low / Medium / High) ----
    def risk_level(row):
        if row["OverTime"] == "Yes" and row["WorkLifeBalance"] <= 1:
            return "High"
        elif row["OverTime"] == "Yes" or row["WorkLifeBalance"] <= 2:
            return "Medium"
        return "Low"
    df["BurnoutRiskLevel"] = df.apply(risk_level, axis=1)

    # ---- Burnout Risk Score (0-100 number) ----
    df["BurnoutRiskScore"] = (
        (df["OverTime"].map({"Yes": 1, "No": 0}) * 50)
        + ((4 - df["WorkLifeBalance"]) / 3 * 50)
    ).round(1)

    # ---- Tenure Band (for career-stage analysis) ----
    df["TenureBand"] = pd.cut(
        df["YearsAtCompany"],
        bins=[-1, 2, 5, 10, 100],
        labels=["0-2 yrs", "3-5 yrs", "6-10 yrs", "10+ yrs"]
    )

    # ---- Stagnation Flag (stuck in role a long time, no promotion) ----
    df["StagnationFlag"] = (
        (df["YearsInCurrentRole"] >= 5) & (df["YearsSinceLastPromotion"] >= 4)
    ).map({True: "Stagnant", False: "Not Stagnant"})

    return df