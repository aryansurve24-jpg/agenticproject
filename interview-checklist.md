# Your interview checklist

Eight questions an interviewer is likely to ask about a project like this. At the end of each module, fill in the rows that module covers, **from your own build**: the file that does it, what you saw in a done check, and one number from the steps under a reply or from LangSmith. By the end of Module 6, this page is your script.

Page 01 copies this file into your `FinnacleDesk` project; fill it in there. Git saves it with your work, and the starters never overwrite it.

Some answers come from what **you** built, and some from the full FinnacleDesk your facilitator shows. Say which is which: "I built the claims tool; the full version adds an allow-list of tools" is a strong, honest answer.

| # | The question | Modules that give you the answer | What to point to |
|---|---|---|---|
| 1 | Walk me through your architecture. Why this many parts? | 1, 3a, 3b, 6 | The chat page, the server, `handle()`, the agent and its tools; what you would not add, and why |
| 2 | How do you know the AI's answer is right? | 2, 6 | The rule ID quoted from the search; the code that removes a made-up rule ID; your evals |
| 3 | What is the agent not allowed to do, and how is that enforced? | 3a, 3b, 4, 5 | The claims tool with no employee-ID input; the refusal before any AI call; the 4-call limit; the code deciding the claim; the manager's approval |
| 4 | What happens when the model's API fails or limits you? | 1 | Three tries with a growing wait, then an apology; the Wi-Fi done check |
| 5 | What data goes to the model, and should it? | 1, 3a | Made-up data only; keys in `.env`; the asker never taken from the message |
| 6 | Which data structure or algorithm does your system rely on, and why? | 2, 3b, 4, 5 | See the table below |
| 7 | What does one answer cost, and how slow is it? | 1 to 4, 6 | The tokens and seconds under a reply; the cost in LangSmith; why Module 3b needs two or three AI calls; the cost and latency lines in your eval report |
| 8 | What did you build, and how did you work? | All | Your Git tags; the piece you built in each module and what was given; Kiro's notes in `guide-history`; one Kiro recommendation you rejected, and why |

## The data structures and algorithms in your build (question 6)

| Module | Where | What it is | Why it matters |
|---|---|---|---|
| 1 | The retries | A wait that doubles each time (exponential backoff) | Gives a busy service room to recover |
| 2 | The handbook search | Vectors compared by similarity; the best k kept (top-k) | Finds meaning, not matching words |
| 2 | The rule-ID check | A set of the IDs the search returned | Membership is checked in one step, however many rules there are |
| 3b | The agent | A graph: a model step, a tool step, and an edge that checks the limits | The path is fixed and testable; it can't loop forever |
| 3b | The guard | A pattern match on staff IDs, before any AI call | No wording can reach the model with someone else's ID |
| 4 | The rule card | A decision table, read from a file | A limit changes without a code change |
| 4 | The duplicate check | A set of (vendor, date) pairs from the employee's earlier claims | Each duplicate check is one lookup, however many claims there are |
| 5 | The claim's life | A state machine: waiting, then approved or rejected | No claim can skip a step or go back |
| 5 | Exactly once | One conditional update, with a signature (a hash) on the link | The first click wins; a changed link is refused |

## Your notes

For each question, write two or three sentences in your own words, with one real number or file name from your build.

1.module 1: the basic architecture of the application is the user interface, the ai model, the api key etc.
module 3a: we added tools in the architecture and gives output according to the tools and thus creating an agent.
module 3b: in this module we created the agent loop using langraph having the limit of 4 ai calls and we added guardrails before the agent to avoid the claims issued by other users.
module 6: we create an architecture to complete ci part of the system in this module. we created the required eval and scenario files, these two files are used to establish the rules for ci and hence the evaluation happens.

2.module 2: we know that these questions are right using the citations that are mentioned which mention the rules ued to build or give this answer.
module 6: in this module we have establised evals and scenarios to check whether the ai is right so we implement ci where in we check using the semantics.

3.module 3a: the agent should use the data provided in the metadata by the user for employee id and hence show an error when even there is no employee id in the meta data aswell and also this is enforced using docstring in the tool.
module 3b:the agent should call the ai for max 4 times in the loop and it is enforced using langraph.
module 4: in the 4th module we restrict the agent in 4 ways, the 1st one is naive prompts where we check for prompt injections, the second is strong prompt, the third is react agent where we decide whether claim is to be sent to a person, the 4th one is enforced guardrails where we check the rules
module 5: the agent is not allowed to approve the claims sent to the manager and also not allowed to change the status of those claims.

4.Module 1: the models api can fail due to various reasons such as server issues, in such cases we should implement exponential back off where in the request is sent 3 times and waiting after each request is sent and then exponenitally reducing the waiting time after each request is sent and still if the requewst fails then we give up.

5.module 1:the data that goes to the model is the users question.
module 3a: the agent should take data from the users meta data and not from the user because it can breach security.

6.module 2: the system uses dictionary and lists to store the vectors etc and also uses vector cosine similarity as an algorithm to find the closest vectors to the questions.
module 3b: the data structure used is json format
module 4: the data structures used are lists and dictionaries to store checks and duplicates.
module 5: the algorith used here is the sha 256 hashing algorithm to implement hmac in  order implement signatures in the system.

7.module 1: the cost of the answer is based on the user question and hence the token count of the answer, and the cost of the answer is based on the number of tokens used, the output tokens are always costlier than the input tokens.
module 2:the answer costs according to the number of relevent chunks sent to the model retrieved by the retriever and the speed depends on the no. of chunks sent to the model.
module 3a: in this module ai is called to choose the relevant answer once and then when the tool gives the relevant answer and then ai is called for the second time when constructing a natural language answer, thus costing for the two calls.
module 3b: in this module as well the costing depends on the no. of times the ai is called however in this module ai is called 4 timed at max.
module 4: the only costing over here is dependant on when ai is called to process the image and depends on the image clarity.
module 6: the cost is to run the eval files on ci on github side. other processes like installing dependencies and creating a vm takes very less time.

8.module 1: we are trying to build finnacledesk a finance help desk module by module and in this module we built the calling functionality of the gemini api by establishing and using various functional requirements and generating the execution plan according to the requirements ans then executing the changes and finally achieved an answer for the question "what is finnacledesk" and recieved a feasible answer.
module 2: we built a system to implement rag which used embedding models to convert chunks to embeddings or vectors and then used vector cosine similarity to find the relevant chunks and develop an answer, we did this using the 4 steps.
module 3a: we created tools in module 3a according to the various requirements in the build.
module 3b: we used langraph to to create and limit the agent loop in which the ai is called at max 4 times.
module 4: this module implements the architecture by enforcing 3 rules fin-001,fin-003,fin-008 and approve when all the three rules are approved. we also implemented a helper function  which uses normalization logic and hence file accordingly or flag a problem.
module 5: based on the module i built links.py where in we built 4 functions which are sign(), make_token(), check_token() and record_decision. we then ran the code and the test and then added a tag and pushed it.
module 6: in this module in order to do ci in github we built evals.yml and scenarios.yml and also added 2 scenarios to fit the eval better then we added a tag and pushed it.