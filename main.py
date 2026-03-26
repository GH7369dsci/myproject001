def main():
    print("Hello from myproject001!")
    response = requests.get("https://api.github.com")
    print("Status Code:", response.status_code)
    print("Headers:", response.headers)


if __name__ == "__main__":
    main()
