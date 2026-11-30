select
    'current' as source_system,
    id as order_detail_id,
    order_id,
    product_id,
    quantity,
    unit_price,
    cast(discount as decimal(5, 2)) as discount,
    status_id,
    cast(nullif(date_allocated, '') as date) as date_allocated,
    purchase_order_id,
    inventory_id
from {{ source('raw', 'order_details') }}
