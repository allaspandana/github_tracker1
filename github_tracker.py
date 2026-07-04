import requests

def github_tracker():
    print("=" * 50)
    print("          GitHub Tracker")
    print("=" * 50)

    username = input("Enter GitHub Username: ").strip()

    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            print("\n===== GitHub User Details =====")
            print(f"Username           : {data['login']}")
            print(f"Name               : {data.get('name', 'Not Available')}")
            print(f"Public Repositories: {data['public_repos']}")
            print(f"Followers          : {data['followers']}")
            print(f"Following          : {data['following']}")
            print(f"Public Gists       : {data['public_gists']}")
            print(f"Account Created    : {data['created_at']}")
            print(f"Profile URL        : {data['html_url']}")
            print("=" * 50)

        elif response.status_code == 404:
            print("\n❌ User not found!")

        else:
            print(f"\nError: {response.status_code}")

    except requests.exceptions.RequestException:
        print("\n❌ Check your internet connection.")


if __name__ == "__main__":
    github_tracker()