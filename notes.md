# NOTES

## Day 1

### DNS Lookup steps

- browser asks computer to check in local DNS cache if a domain name matches and the corresponding ip address to that address is available then proceeds to negotiate with the server on that address

- If local DNS cache don't have any match for the domain name, it goes through the network to ask the DNS server for a match and proceeds to negotiate with the server

### HTTP Request structure

- Start Line -> Headers -> empty line -> body(Optional)
- It's the structure of an http request
- The start line has METHOD + PATH + HTTP Version

### HTTP Response structure

- HTTP Version + Status Code + reason (Usually in one word ex. CREATED)
- Optionally it contains a body as well

## Day 2

### CheatSheet

In the "OverTheWire:Bandit" game it uses ssh so the commands I am using are listed below

- ```bash
  ssh -p [PORT] [USERNAME]@[HOSTNAME]
  ```

  using this command will prompt for any required password if necessary

- Some example commands are `ls, cd, cat, file, du, find`

- to printout the contents of a file use the `cat` command

- When using bash a file named with dash " - " can be mistaken for a flag for a command. To solve this issue use the format `./-`

- If a file name has a space in the name then it can be referred to by using "\" for example `--file\ name--`

- If a file or folder name starts with "." then it is usually hidden when using the `ls` command. To see it `ls -a` command needs to be used.

- To find a file use find command example with flags with find command `find . -type f -size 1033c -exec file {} + | grep "ASCII text"`
  - "f" in type flag stands for regular files(ex. jpeg/txt)
  - "1033c" in -size flag is for the specific size of the file
  - exec flag is for executing another command on the result of find command which finds the type of data inside a file (ex. ASCII text, empty, data)
  - {} is a placeholder, it is dynamically filled by find for each file it finds
  - '-' symbol marks the end of exec command and '|' uses output from the left of it and use it to run the grep command on

## Day 5

### GIT

- `git commit` means I am committed to my changes which means my changes will be saved after the most recent change done to which ever branch I am in right now and saved as a commit
- `git branch` is used to create a parallel working system to other works being done to the system which is helpful to keep track of changes without complicating the main code base and work in a separate branch
- `git merge` works by merging changes between two branches essentially making them into one

## DAY 6

### SQL

Some Sample SQL Queries are listed below

- `SELECT * FROM [Table_name] WHERE [Column_name == "String"]` Selects whole table where the specified columns value matches what is asked
- `SELECT * FROM [Table_name] ORDER BY [Column_name] {optional: ASC/DESC}` Selects whole table and orders it according to specified column and can be made to follow ascending or descending order
- `SELECT * FROM [Table_name]` Selects all column and rows(Whole table)
- `SELECT * FROM [Table_name] JOIN [Table_name] ON [Table_name].[Column_name] == [Table_name].[Column_name];` Selects all columns and rows(Whole tables) from two tables and join them based on the specified column name

## DAY 7

### Docker and Postgres

- The command to run postgres using docker `docker run --name lab-db --POSTGRES_DB=lab -e POSTGRES_USER=lab -e POSTGRES_PASSWORD=labpass123 -p 5432:5432 -d postgres`

- The command to go inside the container of postgres `docker exec -it lab-db psql -U lab -d lab` and check it is running execute `SELECT version();`

## DAY 9

### Connect API and PostgreSQL

Endpoints and their functionalities are listed below, with SQL representation

- GET `/items` Returns list of all items. a optional query parameter `limit` can be used to limit how many items are returned. `SELECT * FROM items`

- GET `/items/{index}` Returns the exact item from the specified 'index'. `SELECT * FROM items WHERE id = index`

- POST `/items` Adds a new item with a new id for it to the existing list of items. `INSERT INTO items (id, name, price) VALUES (next_available_id, items.name,items.price)`

## Day 10

### Creating account and login

- 'Authentication' is what is says, finding out your identity. It checks who you are in our case your email and password

- 'Authorization' is what the word is, finding out if you have the access to certain things. In our case items.

## Day 11

### Attacking the API

From [OWASP](https://owasp.org/projects/top-ten) these are 3 vulnerabilities applicable.

- 'Mishandling of exceptional conditions' Because there are a lot of edge cases left in the api that can just directly cause a crash or make it behave unpredictably.

- 'Security misconfiguration' as the api lacks appropriate checks to validate inputs from user to prevent them from accessing information they are not supposed to

- 'Injection' can be used to manipulate the behavior of certain API endpoints to behave in ways they are not meant to.

- I tried injecting the sql +OR+1=1-- to see if I can manipulate the endpoint /items/id but it failed as flask tried to decode it as id which is integer.
