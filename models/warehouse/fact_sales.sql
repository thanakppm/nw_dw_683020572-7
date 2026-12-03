with current_orders as (
    select * from {{ ref('stg_orders') }}
),

legacy_orders as (
    select * from {{ ref('stg_legacy_orders') }}
),

orders as (
    select * from current_orders
    union all
    select * from legacy_orders
),

current_details as (
    select * from {{ ref('stg_order_details') }}
),

legacy_details as (
    select * from {{ ref('stg_legacy_order_details') }}
),

details as (
    select * from current_details
    union all
    select * from legacy_details
),

sales as (
    select
        d.source_system,
        d.order_id,
        d.order_detail_id,
        d.product_id,
        d.quantity,
        d.unit_price,
        d.discount,
        d.status_id,
        d.date_allocated,
        d.purchase_order_id,
        d.inventory_id,
        o.order_date,
        o.employee_id,
        o.customer_id,
        o.shipper_id,
        o.shipped_date,
        o.paid_date
    from details as d
    inner join orders as o
        on d.source_system = o.source_system
        and d.order_id = o.order_id
)

select
    cast(strftime(s.order_date, '%Y%m%d') as integer) as order_date_key,
    dc.customer_key,
    de.employee_key,
    dp.product_key,
    coalesce(ds.shipper_key, 0) as shipper_key,
    s.source_system,
    s.order_id,
    s.quantity,
    s.unit_price,
    s.discount,
    s.quantity * s.unit_price * (1 - s.discount) as net_amount,
    s.status_id,
    s.date_allocated,
    s.purchase_order_id,
    s.inventory_id,
    s.shipped_date,
    s.paid_date,
    current_timestamp as insertion_timestamp
from sales as s
inner join {{ ref('dim_customer') }} as dc
    on s.customer_id = dc.customer_id
inner join {{ ref('dim_employee') }} as de
    on s.employee_id = de.employee_id
inner join {{ ref('dim_product') }} as dp
    on s.product_id = dp.product_id
left join {{ ref('dim_shipper') }} as ds
    on s.shipper_id = ds.shipper_id
