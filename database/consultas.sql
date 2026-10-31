-- 1. Consultar todos os pedidos
SELECT *
FROM pedidos;

-- 2. Contar pedidos por status
SELECT
    status,
    COUNT(*) AS total_pedidos
FROM pedidos
GROUP BY status;

-- 3. Consultar atrasos por região
SELECT
    regiao,
    COUNT(*) AS total_entregues,
    SUM(
        CASE
            WHEN tempo_real_entrega_min > tempo_estimado_entrega_min
            THEN 1
            ELSE 0
        END
    ) AS total_atrasados
FROM pedidos
WHERE status = 'Entregue'
GROUP BY regiao
ORDER BY total_atrasados DESC;
