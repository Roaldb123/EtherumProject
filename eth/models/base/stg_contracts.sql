{{ config(materialized='view') }}

select
    cast(address as string) as address,
    block_number,
    bytecode,
    date,
    last_modified

from {{ source('eth', 'contracts') }}
