# EntropyCal - Password Entropy and Breach Checker

<div align="center">
  <img width="30%" alt="logo" src="lib/logo.png" />
</div>

<div align="center">
  
[![Built With Python](https://img.shields.io/badge/Built_With-Python-skyblue?style=for-the-badge&labelColor=orange)](https://www.python.org/)
[![GUI Built With Tkinter](https://img.shields.io/badge/GUI-tkinter-skyblue?style=for-the-badge&labelColor=orange)](https://docs.python.org/3/library/tkinter.html)
[![Packaged With Pyinstaller](https://img.shields.io/badge/Packaged_With-Pyinstaller-skyblue?style=for-the-badge&labelColor=orange)](https://pyinstaller.org)
[![API](https://img.shields.io/badge/API-HaveIBeenPwned-skyblue?style=for-the-badge&labelColor=orange)](https://haveibeenpwned.com/api/v3)
[![Platform](https://img.shields.io/badge/Platform-Windows-skyblue?style=for-the-badge&labelColor=orange)](https://www.microsoft.com/en-in/windows?r=1)

</div>

<hr>

<br>
<br>

<div align='center'>

<img  alt="demo" src="lib/entropycal-demo.gif" />

</div>

<br>
<br>
A Windows desktop application built with Python and Tkinter that calculates the Password Space Entropy of a password to estimate its strength, and checks whether it has appeared in known data breaches using the Have I Been Pwned (HIBP) API.

<br>
<br>

<hr>

<br>

> [!CAUTION]
> This application measures the strength of the password based on two indicators:
> <br>
> - Password Space Entropy: The theoretical complexity of the password.
> - Breach Data: Has the password previously appeared in a breach.
><br>
> This application should not be taken as the only factor to estimate the strength of the password.

<br>
<hr>
<br>

# About 

<br>

***What does this application do?***
<br>
<br>
EntropyCal calculates the entropy of your password, displays the missing character sets, the applied character sets, and the resulting bits of entropy.
<br>
<br>

***What makes this different from other available tools?***
<br>
<br>
There are two key components that set this apart:
1. Privacy: EntropyCal runs locally — you do not need to worry about entering your password into a third-party, cloud-based website. Everything runs on your device.
2. Breach Detection: EntropyCal uses the Have I Been Pwned database to check if your password has previously appeared in a breach. The same database trusted by 1Password, Cloudflare, and Mozilla Firefox.
<br>
<br>

***Does EntropyCal require an internet connection?***
<br>
<br>
Not necessarily. Calculating the entropy of your password does not require internet access. However, checking whether your password has appeared in a breach does require an internet connection for the API call.
<br>
<br>

***Is the entered password safe?***
<br>
<br>
Yes. EntropyCal uses k-anonymity to check whether the password has been breached without sending the actual password over the internet. Your password never leaves your local machine, nothing is stored, and the input is cleared from memory once used.
<br>
<br>

***Do I need to clone the repository or have Python installed to run it?***
<br>
<br>
No. Simply download the latest executable from the [releases](https://github.com/girishatindra/entropycal/releases/tag/v1.0.3) page and run it. Python does not need to be installed or configured.
<br>
<br>

***How do I use it?***
<br>
<br>
Enter your password and click the Check button. That is all.
<br>
<br>

***Why did I create this?***
<br>
<br>
While researching password strength, I came across the concept of entropy and decided to build a tool that does not rely on a browser, has its own GUI, and runs entirely locally. Along the way, I integrated the HIBP API to check whether a password had been breached, making EntropyCal a more well-rounded and reliable tool.
<br>
<br>
This application upholds the Confidentiality and Integrity of user data while maintaining the availability of the application at all times.
<br>
<br>
<br>

## How EntropyCal Works

<br>

EntropyCal has two core functions:

- Password Space Entropy: Measures the size of the theoretical search space an attacker must exhaustively search, calculated as `L × log₂(P)` where `L` is the password length and `P` is the character pool size.
- Breach Data: Queries the Have I Been Pwned database of over 500 million breached passwords to check for occurrences of the password in a known breach.
<br>
<br>

### Password Space Entropy
<br>
EntropyCal uses a dedicated module that first identifies the character sets present in the password and then calculates entropy based on the resulting pool size.
For example:
<br>
Password123 — this contains uppercase letters (26), lowercase letters (26), and digits (10),
giving a pool size of 62 and a length of 11 characters.

`L × log₂(P)` = `11 × log₂(62) ≈ 65 bits`, which represents `2^65`. Nearly 37 quintillion possible combinations.

<br>
Strength is determined against the following benchmark values:

- 0 – 35 bits = Very Weak
- 36 – 50 bits = Weak
- 51 – 79 bits = Moderate
- 79 – 111 bits = Strong
- 112 and above = Very Strong
<br>
<br>


## Breach Data

EntropyCal uses a dedicated module to query the HIBP API and filter the results to determine whether the entered password has appeared in a known breach. The k-anonymity model is used to ensure the password never leaves the local machine.

<br>

### K-Anonymity

At its simplest, k-anonymity is the concept of hiding in a crowd. In practice, your password is first converted into a SHA-1 hash. Only the first 5 characters of this hash are sent to the API. The API responds with a collection of hashes that share the same 5-character prefix. EntropyCal then iterates over this list, matching the 5-charecter suffix of your hash against each entry until a match is found, like finding a needle in a haystack. This ensures your original password is never transmitted over the internet.

<br>
<br>
<hr>

<br>

### Limitations — when used as the sole indicator
Password Space Entropy is a broad indicator it reflects the total number of possible combinations based on the character count and pool size, but says nothing about how guessable or predictable the password actually is. On its own, it is a weak measure of true password strength.
<br>
<br>

- For a detailed breakdown of its limitations, read my blog: [From cracking to hardening](https://medium.com/@girishatindra/pi-fi-hacking-from-cracking-to-hardening-76c8176bc675)
- To understand the real-world consequences of a weak password, read my blog: [Beyond Cracking the 4-Way Handshake: How I Used hcxdumptool, Hashcat, and OSINT to Compromise a Router](https://medium.com/radio-hackers/beyond-cracking-the-4-way-handshake-how-i-used-hcxdumptool-hashcat-and-osint-to-compromise-a-62a968cb0611)

<br>
<br>

## :telephone_receiver: Contact
Have questions, feedback, or suggestions? Feel free to reach out:
- - [![Gmail](https://img.shields.io/badge/gmail-girishatindra@gmail.com-white?style=social&logo=gmail)](mailto:girishatindra@gmail.com)
