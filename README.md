# Email campaign incrementality and customer targeting

**If a retailer can send only 10,000 emails, who should get one?** I used a randomized experiment with 64,000 existing customers to separate the value of sending email from the value of choosing recipients.

[Read the three-page decision brief](decision-brief.pdf) · [Explore the executed notebook](analysis.ipynb) · [Review the analysis plan](analysis/analysis_plan.txt)

## The decision

Pilot the men's merchandise campaign with a randomized holdout. If volume is capped, keep a random selection group at the same volume before investing in a targeting model. Both campaigns lifted revenue, but the evidence for spending more on customer selection was weak.

## 1. Did email generate additional sales?

Kevin Hillstrom's [MineThatData experiment](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html) randomly assigned customers to one of two merchandise emails or a no-email holdout. I measured **two-week revenue per assigned customer**, including every customer who spent nothing.

![Mean revenue lifts of $0.770 and $0.424 per assigned customer, with both confidence intervals above zero.](figures/revenue-lift.png)

| Assignment | Customers | Visited | Purchased | Revenue per customer | Spend per buyer |
|---|---:|---:|---:|---:|---:|
| No email | 21,306 | 10.62% | 0.573% | $0.653 | $114.00 |
| Men's merchandise | 21,307 | 18.28% | 1.253% | $1.423 | $113.53 |
| Women's merchandise | 21,387 | 15.14% | 0.884% | $1.077 | $121.89 |

**The choice of denominator changes the ranking.** Buyers in the women's campaign had the highest average spend, but the men's campaign converted a larger share of customers. Comparing only buyers conditions on a decision the email can influence. Revenue per assigned customer captures both effects. The labels describe the merchandise, not the recipients.

## 2. Could a model do better?

I used pre-campaign shopping history to predict spending under each email and under no email. The selected policy contacted half the customers. Under a **40% contribution margin and $0.02 per send**, its estimated contribution was $0.283 lower per eligible customer than sending the men's campaign to everyone.

![Held-out targeting differences with 95% intervals. Targeting trails full sending, while the comparison with random sending at 50% is inconclusive.](figures/policy-value.png)

The comparison with full sending mixes two decisions, who receives email and how many people receive it. When random selection reached the same 50% in expectation, the estimated gap narrowed to −$0.090 per eligible customer. Its 95% interval ran from −$0.235 to +$0.055. The data leave room for a loss or a small gain.

## 3. Who gets the limited sends?

A likely buyer might purchase anyway. I compared ranking by **prior spending**, **purchase probability** and **predicted incremental revenue** with random selection, holding the email and number of sends fixed.

![All six paired confidence intervals cross zero for rankings versus random selection at 10,000 and 54,000 sends.](figures/equal-volume.png)

At 10,000 sends, purchase probability had the largest estimated advantage over random selection, **+$0.108 per eligible customer** (95% interval −$0.041 to +$0.257). At 54,000 sends, prior spending ranked first. Neither result justifies choosing a winner. These comparisons were added after the first test results and remain exploratory.

**Next experiment.** Fix one volume and one model before launch. Randomly assign a fresh cohort to no email, random selection, prior-spend ranking or model ranking. Use identical content and equal send rates in the three sending arms. Compare 14-day revenue per eligible customer, then account for actual margin, delivery costs, refunds and unsubscribes.

## Methods and limits

- **Experiment checks.** SQL and pandas totals reconcile. Assignment counts show no sample ratio mismatch signal (p = 0.904). The largest absolute standardized baseline difference is 0.014. I retained all rows because the source has no persistent customer ID.
- **Inference.** I used Welch intervals and Holm correction for the two primary revenue tests, with regression adjustment and 3,000 bootstrap draws as checks. The figures show marginal 95% confidence intervals.
- **Policy evaluation.** I split the data by assignment into training (38,400), validation (12,800) and test (12,800). Ridge regressions estimate spending and logistic regression estimates purchase probability. Augmented inverse probability weighting (AIPW) uses the randomized assignment probabilities to estimate policy value. I checked results with inverse probability weighting.
- **Limits.** Just 127 test customers purchased. The policy intervals condition on the fitted models. The fixed-volume comparisons use 2,000 and 10,800 held-out sends to match the full-cohort proportions. Costs are assumptions. This 2008 experiment covers one retailer and two weeks, so the results do not establish long-term retention or current profitability.

## Reproduce the analysis

The notebook includes the executed outputs. To rerun it, use Python 3.13 from the repository root.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python fetch_data.py
python run_analysis.py
python make_figures.py
```

The download script verifies the source CSV against its SHA-256 checksum. If the host is unavailable, download the original file from [Hillstrom's study page](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html) and place it in `data/` under its original name. The raw CSV and row-level outputs stay local. The notebook writes aggregate tables and diagnostics to `analysis/results/`. The chart script reads those tables and refreshes the three figures above.

[SQL aggregation](analysis/campaign_summary.sql) · [Sample ratio mismatch](https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/) · [Doubly robust policy evaluation](https://arxiv.org/abs/1103.4601)
