-- Kaç müşteri ve kaç tahmin var?
SELECT
    (SELECT count(*) FROM customers) AS musteri_sayisi,
    (SELECT count(*) FROM churn_predictions) AS tahmin_sayisi;

-- En yüksek kayıp olasılığına sahip 10 test müşterisi.
SELECT c.customer_id, c.contract, p.actual_churn, p.predicted_churn,
       round(p.churn_probability::numeric * 100, 1) AS kayip_olasiligi_yuzde
FROM churn_predictions AS p
JOIN customers AS c USING (customer_id)
ORDER BY p.churn_probability DESC, c.customer_id
LIMIT 10;

-- Modelin son eğitim sonuçları.
SELECT model_name, training_rows, test_rows, accuracy, precision, recall, f1
FROM model_metrics;

-- Modelin kaçırdığı gerçek ayrılmalar.
SELECT count(*) AS kacirilan_musteri
FROM churn_predictions
WHERE actual_churn = 1 AND predicted_churn = 0;

-- Sözleşme türüne göre toplam müşteri ve gerçekten ayrılan müşteri sayısı.
SELECT contract,
       count(*) AS musteri_sayisi,
       count(*) FILTER (WHERE churn = 'Yes') AS ayrilan_sayisi
FROM customers
GROUP BY contract
ORDER BY ayrilan_sayisi DESC;

-- Rapordaki süre karşılaştırması: yalnızca tahmin tablosu.
EXPLAIN (ANALYZE, BUFFERS)
SELECT p.customer_id, p.actual_churn, p.predicted_churn, p.churn_probability
FROM churn_predictions AS p
ORDER BY p.churn_probability DESC, p.customer_id
LIMIT 10;

-- Rapordaki süre karşılaştırması: müşteri tablosuyla JOIN.
EXPLAIN (ANALYZE, BUFFERS)
SELECT p.customer_id, c.contract, p.actual_churn, p.predicted_churn, p.churn_probability
FROM churn_predictions AS p
JOIN customers AS c USING (customer_id)
ORDER BY p.churn_probability DESC, p.customer_id
LIMIT 10;
