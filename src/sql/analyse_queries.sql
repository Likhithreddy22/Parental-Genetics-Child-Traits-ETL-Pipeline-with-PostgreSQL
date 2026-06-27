-- Blood Group Distribution

SELECT "Predicted_Child_Blood_Group",
       COUNT(*) AS f
FROM parental_data
GROUP BY "Predicted_Child_Blood_Group"
ORDER BY f DESC;


-- Average Parent Ages

SELECT
    AVG("Father_Age") AS avg_father,
    AVG("Mother_Age") AS avg_mother
FROM parental_data;


-- Disease History vs Health Risk

SELECT
    "Family_Disease_History",
    "Predicted_Health_Risk",
    COUNT(*) AS total
FROM parental_data
GROUP BY
    "Family_Disease_History",
    "Predicted_Health_Risk"
ORDER BY total DESC;