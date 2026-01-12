# OracleDB-Exceldata_updates_fromlocal
This Code snip will help to connect oracle database from local\sys. Insert\update data from excel to oracle table. 

Steps: 

1. Connect to Oracle DB. In this example, we are connecting to Oracle database 23ai.

2. Code will connect to DB, if not raises error. 

3. After successful connection, it will load data from excel file from local. 

4. We can also add few mandatory columns to be available in excel to validate and match with table schema. 

5. Update the existing table, if there is no matching record. 