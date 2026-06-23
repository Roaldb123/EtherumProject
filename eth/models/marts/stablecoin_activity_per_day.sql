select

    date,
    token_address,
    sum(safe_cast(value as numeric) / 1000000) as total_usd_value

from {{ ref('stg_token_transfers') }}

group by 1,2
