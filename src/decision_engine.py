def generate_campaign_decisions(financial_data, evidence_data):
    results = {}

    for campaign, data in financial_data.items():
        campaign_evidence = evidence_data[
            evidence_data["Campaign"] == campaign
        ]

        result = data.merge(
            campaign_evidence[
                ["Recommendation", "Observed_Uplift",
                 "CI_Lower", "CI_Upper", "Evidence_Status"]
            ],
            left_on="Financial_Recommendation",
            right_on="Recommendation",
            how="left"
        )

        def classify(row):
            if row["Financial_Recommendation"] == "Do Not Target":
                return "Do Not Target"

            if (
                row["Financial_Recommendation"] == "High Potential"
                and row["Evidence_Status"] == "Promising"
            ):
                return "Prioritise for Controlled Pilot"

            return "Review"

        result["Final_Decision"] = result.apply(classify, axis=1)

        results[campaign] = result

    return results
