-- 1
SELECT c.nome, c.email, p.total
FROM clientes c
JOIN pedidos p ON c.id = p.id_cliente
WHERE p.total > 100
ORDER BY c.nome;

--2
SELECT c.nome, COUNT(p.id) AS total_pedidos
FROM clientes c
JOIN pedidos p ON c.id = p.id_cliente
GROUP BY c.nome;
