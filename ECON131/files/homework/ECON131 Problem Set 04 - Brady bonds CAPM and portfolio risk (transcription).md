# ECON 131 — Problem Set 4
Source: Canvas assignment 909112, dated 2026-11-10. Transcription of uploaded PDF, including answer-key figure; original PDF not included in this commit.

Please bring handwritten work to lecture. No late or email submission.

## 1. Brady bond
Mexico issues a Brady bond with 7 years remaining, coupon 11%, face value $100, price 95. Only par is collateralized by US Treasury bonds. US spot rate is 4% for all maturities.
a. Calculate the present value of collateral.
b. Write the equation for stripped YTM.
c. Write the equation estimating default probability p each period.

Official key, page 1:
- Collateral = 100/(1.04)^7 = 75.99.
- Stripped value = 95 − 75.99 = 19.01.
- 19.01 = sum from t=1 to 7 of 11/(1+y)^t.
- 19.01 = sum from t=1 to 7 of 11(1−p)^t/(1.04)^t.

## 2. CAPM
Treasury bill rate 2%, expected market return 8%.
a. Market risk premium?
b. Required return with beta 2?
c. If beta 0.6 offers expected return 7%, overpriced or underpriced?

Official key: a. 6%; b. 2% + 2(8%−2%) = 14%; c. 2% + 0.6(8%−2%) = 5.6%; expected return exceeds required return, so underpriced.

## 3. Portfolio Sharpe ratio
Portfolio: 30% stock A, 70% stock B. Expected returns 10% and 20%; SDs 0.6 and 0.4; correlation 0.1; risk-free rate 1%. Find Sharpe = (E(p)−rf)/SD(p).

Official key: E(p)=0.3(0.10)+0.7(0.20)=0.17. Variance = 0.3²(0.6²)+0.7²(0.4²)+2(0.3)(0.7)(0.1)(0.6)(0.4)=0.12088. SD=0.348. Sharpe=0.16/0.348=0.46.
