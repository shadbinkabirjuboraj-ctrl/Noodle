
                    23/12/2026
++++++++++++++++++++++++++++++********************
Completed the step 5 after a mental breakdown. spent 2 hours sorting everything and just found
out the the hole freaking port is busy. just had to change port number. WHat a waste.

1. completed GitHub repo.
2. Imported necessary libraries.
3. updated python .venv
4. made the skelation of project.

by 1 or 2 days the app will be deployed and the rest will follow.
                (11:25 PM, 23/12/2026)
++++++++++++++++++++++++++++++********************


                    23/12/2026
++++++++++++++++++++++++++++++********************
Completed the phase 1 completely. now the website is on live ("https://noodle-wckt.onrender.com/")

1. base HTML done.
2. CSS properties included.
3. home page created.
4. Full project tested.

now, will start working on frontpage. The account and Login system.
                (3:28 PM, 25/12/2026)


                    26/12/2026
++++++++++++++++++++++++++++++********************
Completed most of sign-up GET and POST. the database is also established through supabase. Awesome to be honest.
web currently have:

1. A database
2. Sign up functionality with get and post
3. Working "module" with user restrictions.

Tomorrow will finish the login frontend page and probably rest of of sign in and login functions
                (12:51 AM, 26/12/2026)


                    27/12/2026
++++++++++++++++++++++++++++++********************
Brain roited through meaningless search of a good wallpaper. successfully wasted 1.5 hours. But, still have implemented many things
today.

1. Completed login, logout, signin pages.
2. Connected each HTML to the respective files.
3. Created online address for each pages and tested through many attributes.
4. Connected the supabase DATABASE to the Render and also to the auth.py from dependencies, now it stores the authorized user's info
   directly to the database of supabase and can see and edit the file.

currently stopped at step 6 of phase 2. My next objective is to complete the design first. Put some light on it. Already have created
a flow using buttons so don't have to write manual address's anymore. the first one will take time but after that all could be done by
1 to 2 hours max, even 40 mins.

should be completed by monday. if not completed then I will move forward with phase 2, Design can wait
                (12:30 AM, 27/12/2026)

                    28/12/2026
++++++++++++++++++++++++++++++********************
Have a basic working design now. did not done much since i just came from 8 hours shift. But design now looking good and got to use enhancers for images.
That was such a brilliant move but Ai looks bit slopy on complicated images.

Upcoming plans:

1. complete the basic design of Home page, then sign up, login page. I will design the module page after everything is final.
2. I have some ideas about cool design and this time it's working.

by tomorrow the web should have a decent design and interface, would try to use wvif or just copy some code clips from free source webs.

                (1:01 AM, 28/12/2026)


                    28/12/2026
++++++++++++++++++++++++++++++********************
went through a frenzly and I have completed my objective regardless. Now the website have a decent interface. I will enhance these significantly after finishing
this part 1.

Today:

1. Implemented Login, Signup, Home html and css. all have more or less decent interface.
2. Updated both POST and GET router in modules for .update function for each module.
3. Updated both POST and GET router in modules for .archive (currently used for delete) for each module.
4. Tested through pytest and also individual testing and all hase passed successfully.
5. Tested the newly implemented SQL query and also the table data and all data are matched.

Tomorrow after work I will start with concepts first and start phase 3.

                (11:30 PM, 28/12/2026)


                    30/12/2026
++++++++++++++++++++++++++++++********************
Not much today. Before going to work i found out the sources of the codeart that's been trending, Found some very good sources with proper code. What i learnt that
rn the most efficient way
to use it is by using ASCII. that's cool. I will probably use the text one as a front main name.

1. Created a S3 bucket for storage. Added some requirements to the bucket like, type=PDF, access=PRIVATE, max-size= 10 MB.
2. Added the policies so only rhe authenticated user's with their access token can access it.

Tomorrow is my off cuz the shift changed, so i will implement the rest of the steps and so on. Didn't continue today cuz I could not understand the concepts properly
                (12:48 AM, 30/12/2026)



                    30/12/2026
++++++++++++++++++++++++++++++********************
Had a rough day rough day. Did not had any work but still got a call. and it was fucked. Now the work:

1. just revised the concepts and so on. No implementations this time. :'(

I will implement the rest of the steps and so on. If, I don't have work

                (12:45 AM, 31/12/2026)


                    01/01/2027
++++++++++++++++++++++++++++++********************
Got a sudden call from work so could not do much. much still completed some after watching fireworks of new year.

1. Implemented the authenticated user varification methods for s3 bucket. now it uses token for varified user instead if a general client.
2. Updated the auth.py as well. now it uses the get_client(token) instead of just get_client().

Hopefully i cant finish the rest tomorrow on god. task 1 completed.
                (12:44 AM, 01/01/2027)


                    01/01/2027
++++++++++++++++++++++++++++++********************
today I implemented quite heavy stuffs quickly.

Today's menu:
1. Implemented module clickable function. Now I can click on a module on /modules page and goes to /modules/{{ module_id }}. Which is only a html. will customize later
2. Implemented module details page. it noe shows an universal deadline(ONLY DATE FOR SIMPLICITY) and has delete and back button using "<a>"
3. Created 3 SQL tables for Document, Document page and extracted info. each of them are user authenticated and uses RDS policies as per reqs. All of them tested through
   10 rounds of data.
4. Implemented the user document upload function. For now only pdf's can be uploaded. and it also displays on module card board.

Will implement the extractions, rule based extractions, pasted extractions and delete option for files. This will effectively end phase 3 and can
start AI implementations. For now, after completing phase 3, I will make the decision on whatever to upload other types of files or not.
                (11:45 PM, 01/01/2027)


                    02/01/2027
++++++++++++++++++++++++++++++********************
Today I had some few leads. Accidentally started the extraction process before I could connect the PDF extraction pipline to documents_pages SQL. but now all sorted and
today:

1. Implemented PDF extractors. Now when I upload a pdf it's whole page get extracted page by page and extracted texts stored in a in document_pages SQL.
2. The pdf extracts has limit. max 20,000 char | max 200 title char and so on.
3. Then implemented The Rule Based Extractors. It basically extracts specific parts of the texts. Like the sorting chunks from Omega but basic python logic without
   any agents. They extracts the dates, deadlines, requirements, module type etc. Also identify the invalid files (A scan image as a PDF) and flag it(I still store
   them in S3 bucket).

Tomorrow I have morning shift so no more implementations today but tomorrow we will have The Rule Base Extraction fully implemented. At this pace I can complete this
base foundation by the end of the month and I plan to invest 2 weeks learning and developing the frontend as well(Not to deep tbh).
                (20:33 PM, 02/01/2027)
