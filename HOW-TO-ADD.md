# Add a journal entry

One entry is one small PR. No design work.

1. Open `journal.html`. Copy the example block inside the comment to the top of the list, outside the comment.
2. Fill in the title, the date and the note. Delete the parts you do not use (photo, video, link).
3. Change "Last updated" at the bottom of the page.

**Photos.** Never commit a photo straight from a phone. It can hold the exact place it was taken, and this repo is public and keeps every version. Run it through the script first:

```
python3 tools/add-photo.py ~/Downloads/IMG_1234.HEIC congress-hall
```

It makes `photos/congress-hall.jpg`, at most 1600 pixels wide, with the location and all other hidden data removed. It needs Pillow (`pip3 install pillow`), and iPhone HEIC photos need a Mac.

**Videos and streams.** Put them on YouTube or another host and link them here. Do not commit video files.

**Leave out:** travel days, the hotel, the names of people who gave, and anyone who did not agree to be shown.

**Answers.** Only Zaal writes `answers.html`. No agent writes a religious answer.
