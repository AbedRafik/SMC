<h1 align="center">Simple Multiplication Cipher (SMC)</h1>

<p align="center">
  <a href="README.AR.md">العربية</a> 
  |
  <a><strong><u>English</u></strong></a>
</p>

## About the Project

I wrote this script some time ago, when I was still learning Python. At the time, I came up with a random idea about encrypting text using numbers and arithmetic operations, and decided to try implementing it in code.

Back then, I did not have a GitHub account, so I did not publish the code or document the project in a repository. I kept it until I eventually decided to share it here.

The idea was not the result of in-depth research into cryptography. It was simply an idea that came to mind, and I wanted to implement it myself using the programming fundamentals I was learning.

## How Does the Idea Work?
The idea is based on converting Latin letters, digits, and spaces into numerical codes, with each character assigned a unique three-digit code.

Then:

1. The key entered by the user is converted into a number.
2. The plaintext to be encrypted is converted into a number using the same method.
3. The two numbers are multiplied to produce the encrypted result.
4. To decrypt the result, it is divided by the number representing the key.
5. The recovered number is split into groups of three digits and converted back into the original text.

## Project Contents

- `cipher.py`: The main script containing the encryption and decryption operations.

## Usage

The project requires only Python 3 and does not need any external libraries.

```bash
python cipher.py
```

## Notes

This is an educational and experimental project. Its purpose is to implement a simple idea using Python and learn from the process.

I also used this tool for fun when chatting with friends on social media, mostly as a little joke. It is not intended to secure communications or protect sensitive information.

I do not consider this method a replacement for established encryption algorithms, and I do not recommend using it to protect sensitive data or information.

Also, the existence of similar mathematical principles in previous algorithms does not necessarily mean that this experiment is the first implementation of them.

## License

### [MIT](LICENSE)
