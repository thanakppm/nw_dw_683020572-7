-- Q2: ลูกค้า 5 อันดับแรกตามยอดขาย พร้อมเมืองที่อยู่
select
    c.company,
    trim(concat_ws(' ', c.first_name, c.last_name)) as customer_name,
    c.city,
    count(distinct (f.source_system, f.order_id)) as orders,
    round(sum(f.net_amount), 2) as revenue
from main_warehouse.fact_sales f
join main_warehouse.dim_customer c using (customer_key)
group by 1, 2, 3
order by revenue desc, company, city
limit 5
