-- Q4: สินค้าขายดี 5 อันดับแรกตามยอดขาย
select
    p.product_name,
    p.category,
    sum(f.quantity) as quantity,
    round(sum(f.net_amount), 2) as revenue
from main_warehouse.fact_sales f
join main_warehouse.dim_product p using (product_key)
group by 1, 2
order by revenue desc, product_name, category
limit 5
