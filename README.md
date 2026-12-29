**Anant Gaan** · USF Business Analytics and Information Systems · Excel

# How much do property features add beyond list price?

**Recommendation** — Use list price as the first benchmark for estimating sale price. Avoid using this model to promise a closing timeline. The available predictors explain very little of the variation in days on market.

![List price alone and the full model have nearly identical in-sample fit for sale price](analysis.png)

## Model comparison

The Excel project used 2,484 sold properties from 5,000 listings. The same 14 predictors were used in separate regressions for sale price and days on market. A follow-up comparison refit the sale price model using only list price and an intercept.

| Outcome | Inputs | In-sample R² |
| --- | --- | ---: |
| Sale price | List price alone | 0.80421 |
| Sale price | Full model | 0.80485 |
| Days on market | Full model | 0.00481 |

Adding the other 13 predictors improved explained variation in sale price by only **0.064 percentage points**. The asking price already contains much of the information associated with the eventual sale price in this sample.

## Regression Analysis Visualization

![Regression Model Comparison](analysis.png)

## Modeling choices

- Excluded sale-to-list ratio because calculating it requires the sale price.
- Removed square footage after checking its correlation with list price. Retained list price per square foot.
- Represented property type with three indicators and used condos as the reference group.

These results measure fit on the same homes used to estimate the models. A future test should compare performance on later sales. Restricting the sample to sold properties also limits what the analysis can say about homes that never sell.

## Explore the project

[Download the Excel workbook](real-estate-regression.xlsx) · [View the data](data.csv) · [Review the calculations](analysis.py)

The workbook retains all 5,000 source rows. In 2,516 rows the source contains the text 37 in status, sale price and sale-to-list ratio. Their actual status is unknown. The CSV includes only listings marked sold. The list-price-only benchmark is a portfolio extension.

The dataset comes from my USF coursework. The original regression analysis was completed in Microsoft Excel, with supplementary Python checks and visualizations added for this portfolio.

## Run the checks

With Python 3.10 or later, run these commands from the repository folder. The script reads the included workbook and regenerates the chart.

```sh
python -m pip install -r requirements.txt
python analysis.py
```
