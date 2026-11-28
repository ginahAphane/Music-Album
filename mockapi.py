import requests

# ------------------------------------------------------------------
# Replace the placeholder below with the API URL from YOUR OWN
# mockapi.io project (resource name: Album).
# It should look like: https://<your-id>.mockapi.io/Album
# ------------------------------------------------------------------
API_ENDPOINT = "https://6b0ac3dcad1cde8121142f15.mockapi.io/Album"


# ==================================================================
# GET - already complete. Study this as the reference pattern.
# ==================================================================
print("--- GET all songs ---")
try:
    response = requests.get(API_ENDPOINT)
    response.raise_for_status()
    print("Status code:", response.status_code)
    songs = response.json()
    for song in songs:
        print(song)
except requests.exceptions.HTTPError as error:
    print("GET failed:", error)
    songs = []


# ==================================================================
# POST - create a new song on the API.
# TODO: Write the code to create a new song on the API.
# Steps:
#   1. Build a dict called new_song with name and rate.
#   2. Send it with requests.post(API_ENDPOINT, json=new_song).
#   3. Call .raise_for_status().
#   4. Print the status code and response.json().
#   5. Expect status code 201.
# ==================================================================
print("\n--- POST a new song ---")
new_song = {
    "name": "Bohemian Rhapsody",
    "rate": "10"
}
try:
    post_response = requests.post(API_ENDPOINT, json=new_song)
    post_response.raise_for_status()
    print("Status code:", post_response.status_code)   # should be 201
    print("Created song:", post_response.json())
    created_song = post_response.json()
except requests.exceptions.HTTPError as error:
    print("POST failed:", error)
    created_song = None


# ==================================================================
# PUT - replace an existing song's data.
# TODO: Write the code to replace an existing song's data.
# Steps:
#   1. Pick an id from the songs list fetched by GET.
#   2. Build the URL by appending the id: f"{API_ENDPOINT}/{song_id}".
#   3. Build a dict called updated_song with new name and rate.
#   4. Send it with requests.put(url, json=updated_song).
#   5. Call .raise_for_status().
#   6. Print the status code and response.json().
#   7. Expect status code 200.
# ==================================================================
print("\n--- PUT replace one song ---")
if songs:
    song_id = songs[0]["id"]
    put_url = f"{API_ENDPOINT}/{song_id}"
    updated_song = {
        "name": "Under Pressure",
        "rate": "9.5"
    }
    try:
        put_response = requests.put(put_url, json=updated_song)
        put_response.raise_for_status()
        print("Status code:", put_response.status_code)   # should be 200
        print("Updated song:", put_response.json())
    except requests.exceptions.HTTPError as error:
        print("PUT failed:", error)
else:
    print("No songs available to update.")


# ==================================================================
# DELETE - remove a song from the API.
# TODO: Write the code to remove a song from the API.
# Steps:
#   1. Pick an id from the songs list (use a different one from PUT).
#   2. Build the URL by appending the id: f"{API_ENDPOINT}/{song_id}".
#   3. Send it with requests.delete(url).
#   4. Call .raise_for_status().
#   5. Print the status code and response.json().
#   6. Expect status code 200 and the deleted song's data.
#   7. Do a follow-up GET on the same id and confirm it raises
#      an HTTPError (usually 404).
# ==================================================================
print("\n--- DELETE one song ---")
if len(songs) > 1:
    delete_id = songs[-1]["id"]
    delete_url = f"{API_ENDPOINT}/{delete_id}"
    try:
        delete_response = requests.delete(delete_url)
        delete_response.raise_for_status()
        print("Status code:", delete_response.status_code)   # should be 200
        print("Deleted song:", delete_response.json())

        # Follow-up GET to confirm the song is really gone
        check_response = requests.get(delete_url)
        check_response.raise_for_status()
        print("Unexpected: GET after delete still worked:", check_response.text)
    except requests.exceptions.HTTPError as error:
        print("Confirmed: GET on deleted id returned an HTTP error:", error)
else:
    print("Not enough songs to test DELETE.")
