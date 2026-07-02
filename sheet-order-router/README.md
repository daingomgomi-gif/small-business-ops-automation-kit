# CSV-First Sheet Order Router Template

Routes CSV order rows into per-vendor CSV files and a summary. It also accepts `.xlsx` input for local synthetic fixtures when `openpyxl` is installed. This is useful for small businesses that collect requests in a spreadsheet and need clean purchasing batches.

Required columns:

```text
order_id,date,location,item,quantity,unit,vendor,needed_by
```

Run with the synthetic CSV sample:

```powershell
python sheet-order-router/order_router.py --input sample_data/orders_sample.csv --output output/orders
```

The script is CSV-first and always writes CSV outputs so downstream tools can inspect the result easily.
