select

    date,
    transaction_category,
    count(*) as tx_count,
    {{ etherum_conversion('value')}} as sum_eth_value

from {{ ref('transactions_enriched') }}

group by
    date,
    transaction_category
