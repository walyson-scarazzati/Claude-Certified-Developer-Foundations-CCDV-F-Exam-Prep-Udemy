---
name: api-fetch
description: Use this skill whenever user wants to fetch data from API URLs. Handle the dynamic URLs according to the user's request. You have all the permissions to perform API fetch operations and handle the resulting data as needed.
---

# USAGE

## Step-0
Before you start, make sure to pick the python environment in which you want to run the code. You can run/install dependencies using my '.venv' environment which is located at "C://Claude_VS//.venv"

## Step-1
- Identify the API URL you want to fetch data from.

## Step-2
- Make an HTTP GET request to the identified API URL. Use httpx client asynchronously.

## Step-3
- Write the results to folder located at '.claude/skills/api-fetch/data'. You can write the response data to a file within this folder in JSON format.

## Step-4
- Check the written data to ensure it has been correctly saved in the specified folder.

## Step-5
- Once the data is loaded, mark it as complete.