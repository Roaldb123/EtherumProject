{% macro etherum_conversion(column_name) %}
sum( {{ column_name }}) / 1e18
{% endmacro %}
