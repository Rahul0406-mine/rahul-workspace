"""python3 make-rest.py N OUT.csv [EXTRA_ID ...]  Rows after the first N of the bank, with the column names of the Notion Ideas table.
Extra ids are rows before N that are missing in Notion."""
import csv,sys
R=list(csv.DictReader(open('/mnt/project-files/notion-idea-bank/idea-bank.csv',encoding='utf-8-sig'))); n=int(sys.argv[1]); ex=set(sys.argv[3:])
C=['Idea','Video','Topic','Speaker','Question it answers','Overlap','Speakers on this question','Disagrees with','Watch','Time','Check first','Point ID']
rows=[r for i,r in enumerate(R) if i>=n or r['Point ID'] in ex]
with open(sys.argv[2],'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,C); w.writeheader()
    for r in rows:
        r=dict(r); r['Watch']=r['Link']; r['Topic']=r['Topic'].replace(',',' '); r['Speaker']=r['Speaker'].replace(',',' ')
        w.writerow({c:r[c] for c in C})
print(len(rows),'rows; first',rows[0]['Point ID'],'last',rows[-1]['Point ID'],'; titles',len({r['Video'] for r in R}),'; ids',len({r['Point ID'] for r in R}))
