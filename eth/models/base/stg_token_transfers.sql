{{ config(materialized='view') }}

select
    transaction_hash,
    date,
    cast(token_address as string) as token_address,
    value

from {{ source('eth', 'token_transfers') }}
