# AUTHORITATIVE PROJECT METADATA — FIELDS SHOULD BE CURRENT

name: ReadingList_speckit
display_name: drydock Reading List Spec Kit Uat Case
short_description: Drydock uat - ReadingList_speckit builds a Python command line that keeps a list of books to read in SQLite, from a GitHub Spec Kit project that includes a data model. It adds titles, marks them read and lists them, and entries must survive a rebuild of the application. A separate grader, never shown to the build, runs 10 checks of exit code and exact output. The kit then stores three books, edits the specification to filter the list by read status, and rebuilds. 5 more checks cover the filter, and the three stored books must come back unchanged. A final refit with no edit must schedule nothing. Standard library only. Run with drydock uat ReadingList_speckit. Source Repo: none, the specification is original to this kit.
stack: Python
version: 
updated: 
build_state: 
build_sub_state: 
last_analyzed: 
last_planned: 
last_built: 
build_dir: 
brand: 
git_repo: 
release_tag: 
