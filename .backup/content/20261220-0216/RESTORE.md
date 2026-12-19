# Restore
cd .backup/content/20261220-0216
sha256sum -c SHA256SUMS
for z in $(ls *.part-000 | sed 's/.part-000//'); do cat $z.part-* > /tmp/$z; unzip -q /tmp/$z -d restored/; done
See MANIFEST.txt for where each zip came from. Videos can also be re-downloaded from source-urls.txt with yt-dlp.
