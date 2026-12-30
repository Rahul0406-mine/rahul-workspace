# you need to self-host Google Photos RIGHT NOW!!

- Category: content creation
- Creator: NetworkChuck
- Video: https://www.youtube.com/watch?v=Z9q4S0Phq_Q
- Published: 2026-11-25
- Source: speech recognition or YouTube captions held in references/long-form/media. Condensed in our own words, not the full script.

## FIXED (only Rahul changes this section)

- "make sure you never remove important information, even if overlaping" (Rahul, Dec 25, 2026)

## Main point
You can replace Google Photos (or Apple Photos) with Immich, a free open source app that runs on a spare laptop with an external hard drive. It gives you automatic phone backup, access from anywhere, and local AI search for faces, objects and text, with nothing in the cloud. The trade is that backups become your job, so you must keep a copy somewhere else.

## Hook and structure
- Opens with a direct order that repeats the title: "You need to self-host Google Photos right now." The next line lowers the barrier: all it takes is a spare laptop and a hard drive.
- Makes it personal with a privacy worry. Google holds birthdays, holidays and silly moments with his kids. He admits he does not know if they look, "but I know they can."
- Previews the result early (phone backup, faces, his own family portal), then tells a short story about his wife asking a question that moved the project to the top of his list.
- Built as a tutorial in real time: three decisions first, then install, import, phone app, remote access, AI search. Small wins ("Look, photos!"), coffee breaks and a dropped laptop keep long command sections light. GPU and NAS owners get their own marked parts, so other viewers are not lost.
- Late in the video he reveals that the laptop was only the demo and shows his real family system. He then raises the risk (backups), shows the family portal, and closes by teasing part two and praying for the audience.

## Condensed script
### 0:00 Why take your photos back
- Google has almost every moment of his life on its servers and can look at it whenever it wants. He does not know if it does, but he is done with that.
- The tool is **Immich** (not "Image"), free and open source. Everything is stored on things you own and can hold.
- It does automatic phone backup, access from anywhere (through Twingate), memories, face and object detection with local AI, and has an API he used in his family's portal.
- **Story:** He had long known he needed to do this, but it was far down his list. Then, while shopping, his wife asked if their photos and videos were backed up locally anywhere. The answer was no. He made it priority one on the spot, because the memories are too important.
- All commands are in the documentation below the video.

### 1:21 Three things to decide first
1. **How will you reach it from anywhere?** Most photos come from phones, so you want backup and viewing to work anywhere. This is the easiest one: use Twingate. (Sponsor: Twingate, remote access to your home lab, free for this use.)
2. **Where will the photos live?**
   - An external hard drive is enough, or a few if you have a lot. The next level is a NAS (network attached storage).
   - The main thing is to put them somewhere, and to back them up. He names "3 2 1" without explaining it.
3. **Where will the app run?**
   - A spare laptop (his demo, with Ubuntu Server), a virtual machine, or an app on your NAS. The minimum requirements are shown on screen, not read out.
   - His laptop has a GPU, which makes local AI faster and matters for part two. A CPU alone works fine.

### 3:28 Install Ubuntu Server and Docker
1. Flash Ubuntu Server 26.04 to a USB drive and install it on your machine. Turn on OpenSSH during setup so you can log in remotely.
2. Find the machine's IP address and connect with `ssh` and your username. His demo address is 10.70.7.114. Accept the fingerprint and enter your password.
3. Immich runs in several Docker containers, so install Docker with the curl command he gives in the documentation. Enter your sudo password.
4. Run the command that adds your user to the Docker group, so you can use Docker without sudo. Log out and back in.

### 4:44 Get your photos and connect the drive
- Many people, himself included, have more photos in Google Photos than at home. To get them out, use **Google Takeout**: request an export, wait a few days, then download many gigabytes.
- On Linux a plugged-in drive does not just appear. Tell the machine to find it at every start:
  1. Run `lsblk -f` to find the drive. His is named Untitled, formatted as exFAT, listed as sda2. Note the **UUID** (the drive's ID).
  2. Create a place to attach the drive: `sudo mkdir -p /mnt/photos`.
  3. Paste the command that writes a line into the `fstab` file, where Ubuntu looks at boot to see which drives to mount. Replace the filler with your UUID, and set the format to match your drive.
  4. Run `sudo systemctl daemon-reload` so Linux notices the changed file, then `sudo mount -a`.
  5. Check with `ls /mnt/photos`. Your photos should show.
- Create a folder inside `/mnt/photos` for new uploads from phones.
- Make Docker wait for the storage, so nothing breaks at startup. One command creates a folder for custom Docker rules, a second writes the rule that waits for that mount. Then run `sudo systemctl daemon-reload` again.

### 7:34 Install and configure Immich
1. Make a home for it in your home directory, `~/immich-app`, and `cd` into it.
2. Use `wget` to download Immich's Docker Compose file, which says how to build the containers.
3. Use `wget` to download the example env file and save it as `.env`, the name Immich looks for. The leading dot hides it from a plain `ls`.
4. Open it with `nano .env` and change three things:
   - **Upload location:** replace `./library` with your new upload folder on the external drive.
   - **Time zone:** remove the hashtag to activate the line, then set yours. His is America/Chicago.
   - **Database password:** change it to something random and secure.
   - Save with Control X, Y, Enter.
5. Open the Docker Compose file in nano. Under the Immich server's volumes:
   - Leave the upload location alone, since it reads from `.env`.
   - Under the time zone line, add one more volume for your existing photos. The left side is the real folder (`/mnt/photos/` plus your folder name), then a colon, then where it appears inside the container: `/mnt/media/usb`.
   - Line it up exactly with the lines around it. The file is very picky.
6. Start it: `docker compose up -d`. It creates four containers: the Immich server (the app), a Postgres database, machine learning, and Redis for quick memory tasks.

### 10:32 First login and importing old photos
- Open your server's IP address on port **2283** and click getting started. The first account is the admin. After signing up you have to log in again.
- Setup choices:
  - Server privacy: it even asks if you want map data and version checks, which he likes. He keeps those and turns off Google Cast.
  - Storage template: year, month, date. This decides how uploads are organised.
- The library looks empty although 17 or 18 gigabytes are in use, because you have to tell Immich where to look:
  1. Click your profile picture, then Administration, then External libraries.
  2. Add an external library with yourself as owner.
  3. Add a folder, using the path inside the container: `/mnt/media/usb`. You do not add the upload folder, which counts as internal.
  4. Click **Scan**. He forgot at first, so nothing happened. It then found 25 photos and 57 videos and was still looking.
- **Job queues** shows the work in progress: thumbnails, metadata, facial recognition and other machine learning jobs.
- Photos appear while it works, some with errors until processing ends. Immich uses FFmpeg to make clean versions of videos that play easily.
- In Account settings (not Administration), turn on memories and people in the sidebar, and save. People had already found him, Alex and Nick. Faces are found in videos too.

### 13:39 Back up your phone
1. Install the Immich app from your app store. He uses an iPad.
2. Enter the server address: `http://`, your IP address, and `:2283`. This works while you are on your local network.
3. Log in with the same account.
4. You can allow full access to photos. This does not upload everything.
5. Tap the cloud icon at the top right, select the albums to back up, and enable backup. New photos showed up on the desktop very quickly.
- **Limit:** away from home Wi-Fi, for example on cellular, it stops working. Videos will not play, and items with a cloud icon are only cached information.

### 14:38 Reach it from anywhere with Twingate
1. Sign up at Twingate. He says it is free forever, and picks home use for two to four people. Name your network, sign in, and skip to the admin console.
2. Add a remote network, choose on premise, and name it home.
3. Deploy a **connector**. Choose Docker and run the given command on the Immich server. This puts a secure resource inside your network that gives you access from everywhere.
4. Add a **resource**. Twingate is zero trust and not a VPN, so it does not unlock everything. You name exactly what can be reached. He calls the resource Immich, enters the IP address, adds the alias `photos.awesome`, and gives access to the everyone group for now.
5. Install the Twingate app on your device and sign in.
- **Test:** on cellular the page would not load. With Twingate on, `http://photos.awesome:2283` opened Immich, and the photos and videos in the app worked.

### 16:11 Testing the AI search
- "Bear Cave" found a photo with those words in it, so it reads text in images (OCR).
- "Raspberry Pi" found a video of him teaching his daughter to use one. A person plus an object ("me with the QR code") also worked, and People now held more faces.

### 16:58 Adding a NAS
- Mount the NAS on the server. The steps are almost the same, except you connect over the network. The full walkthrough is in the documentation.
- For extra volumes, edit the Docker Compose file so the containers can see them. Bring the containers down and up again, then add the new path in the external library.
- Importing took a long time because he has so much.

### 17:16 Turning on the GPU
1. Stop the containers.
2. Install the NVIDIA drivers and reboot.
3. Set up the NVIDIA container runtime so containers can see the GPU. Connect it to Docker, restart Docker, and check that it worked.
4. Download the extra Immich files for GPU use and edit the Docker Compose file to use them. Start everything again.
5. In Administration, Settings, Video transcoding, turn on hardware acceleration and save.
6. In Settings, Machine learning, Smart search, replace the default model with a better one. The default works pretty well. He pasted in the name of a bigger model from Immich's list, which needs a bigger GPU. He watched it work with `nvidia-smi`.
- **Result:** "FIFA" found everything from texts to contacts. "Soccer ball", "glasses", "blue shirt" and "furry" worked too.
- All that search runs on a laptop with no cloud. It had long amazed him in Google Photos.

### 19:30 His real family system
- The laptop was only a demo. His main system is a spare gaming PC, once an editor's, with a 3090 graphics card. It is overkill, but it is there for part two.
- It holds 19 terabytes, with memories back to 2006.
- **Multiple users:** Immich supports separate accounts with separate photos and uploads that others cannot see. Two problems for his family:
  - Nobody sees your photos unless you share them.
  - The faces you label are separate for each account.
- **His fix:** one shared family account that everyone logs into and backs up to. That is why he is labelled Daddy.
- Searches combine people and actions. "Daddy riding a bike" first returned him on a bike in New York, and "mommy at Christmas" worked too.
- He finds Memories, the trip down memory lane, the coolest part. The map is fun too, for example for their adventures in Japan.

### 21:10 Backups are now your job
- Being in control is also scary, because hard drives fail. The one saving grace of Google or Apple is that they have multiple servers and, he assumes, backups, because they want you to keep paying.
- **His setup:**
  1. The main NAS at home holds about 20 terabytes of family photos. The gaming PC running Immich is connected to it.
  2. A backup runs to more storage at his studio.
  3. A cloud backup goes to **Backblaze B2**, one of the cheaper options. He uses **Arq**, which encrypts the files, so this is not handing his photos over again.
- **If you take only one thing from the video:** have another external drive with your stuff on it, and keep it at your parents' or a friend's house. You want an offsite backup.

### 22:27 Building on the API
- Immich has an API key. You could give it to a local AI agent so it can talk to your photos (not shown), or build it into anything you make.
- **Example:** his family portal has shared prayers, built-in music and Home Assistant. He will cover it in another video. With Immich built in:
  - An "on this day" section shows old memories every day, such as a 2020 vacation with his kids.
  - He can search from the portal: crocodile, or family, Japan and bikes.
- That morning his kids were in the kitchen enjoying old photos and found his wedding pictures.

### 23:49 Is it worth it, and part two
- There are a few steps, but he finds it not that hard and worth it for how powerful it is.
- **Part two:** use the 3090 for AI editing. You could ask for a montage of the last seven Christmases, the last seven birthdays of his middle child, or a vlog of Friday's zoo trip to keep on your own media server.

### 24:13 Closing prayer
- He ends, as in all his videos, with a prayer for the audience, about gratitude for the memories they look back on.

## Doubtful words
- 0:21: the script says "Twilio". From 14:38 to 15:47 it says "Tailscale" and "tailscale.com/networkcheck". The sponsor named at 2:02 and again at 16:11 is Twingate, so Twingate is used throughout. The address is probably twingate.com/networkchuck.
- 5:33 and 6:25: he reads the drive's format as exFAT, then says he is specifying ext4, "which is my format". These disagree. Match your own drive.
- 7:09 and 8:47: exact spelling of the upload folder is not clear ("Immich upload", "image upload").
- 8:26: "LS-ALT", a list command that shows hidden files, probably `ls -alt`.
- 14:59: he names his network "the Ranos" after a movie. Unclear, left out.
- 19:55 and 21:41: his library is 19 terabytes in one place and "right now 20 terabytes" in another.
- 23:05: the portal section is called "the pensive", probably Pensieve. It is called the "on this day" section here.
