select
    'legacy' as source_system,
    id as order_detail_id,
    order_id,
    product_id,
    quantity,
    unit_price,
    cast(discount as decimal(5, 2)) as discount,
    status_id,
    cast(nullif(date_allocated, '') as date) as date_allocated,
    cast(nullif(purchase_order_id, '') as bigint) as purchase_order_id,
    cast(nullif(inventory_id, '') as bigint) as inventory_id
from {{ source('raw', 'legacy_order_details') }}
