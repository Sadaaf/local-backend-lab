# NOTES

## DNS Lookup steps

- browser asks computer to check in local DNS cache if a domain name matches and the corresponding ip address to that address is available then proceeds to negotiate with the server on that address

- If local DNS cache don't have any match for the domain name, it goes through the network to ask the DNS server for a match and proceeds to negotiate with the server

## HTTP Request structure

- Start Line -> Headers -> empty line -> body(Optional)
- It's the structure of an http request
- The start line has METHOD + PATH + HTTP Version

## HTTP Response structure

- HTTP Version + Status Code + reason (Usually in one word ex. CREATED)
- Optionally it contains a body as well
