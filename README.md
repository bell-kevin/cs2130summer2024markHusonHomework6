<a name="readme-top"></a>

# 

![p](https://github.com/bell-kevin/cs2130summer2024markHusonHomework6/blob/main/aligned.PNG)

04 - Homework - Using arrays of data
Due: Tue May 21, 2024 11:59pm
ungraded
Attempt
In Progress
NEXT UP: Submit Assignment
Unlimited Attempts Allowed

Discussion:  For this homework you will be investigating the use of arrays to store information.  You only need one file that does both parts.  Homework assignments are to let you learn about program features and language capabilities.  Our use of characters to index into an array will be used in a later homework and in the last programming assignment of the semester (making and decoding "CryptoQuotes".  

There are two parts to the homework, but please put them in one file.

For part you will sort an array of integers using the Bubble Sort algorithm.  Create a loop to read in integers (first ask how many, then read them in).  Then we will sort the elements of the array using a bubble sort (inefficient but effective).

If there are n elements in the array and you have a boolean variable named didSwap, the algorithm for Bubble sort is:

    for i = 0 to n-2
		didSwap = false
		for j= n-1 downto i+1
			if A[j] < A[j-1]
				swap A[j] and A[j-1]
				didSwap = true
		if didSwap == false 
			break

NOTE:  We can add the check for didSwap == false to the for loop to exit as soon as everything is sorted, rather than always looping through n2 times.

    didSwap = true;
    for(i=0; i <n && didSwap; i++)

The initialization, stop condition, and increment parts of a for loop can contain multiple expressions.

Once you have sorted the integers, print out the sorted array of numbers.

For the second part you will use characters to index an array.  First declare an array of 26 elements, initialize each element to zero.

Then ask for an input string.  Use a "get line" type of input function to put an entire line into a string variable.  Loop through the input string counting the number of each letter.  NOTE:  Make sure you convert all the characters to uppercase.

For example, suppose you have declared your array to be letterArray and the input string is called inputString.  We can write a for loop to loop through every element of input string and count it if it is a letter.

Common functions/methods to use:

length()
isalpha()
toupper()

If we are on input character i we can increment the count for that letter using:

   if (isalpha(inputString[i])
        letterArray[toupper(inputString[i]) - 'A']++;

The method used will vary depending on whether you are programming in Java, Python, or C++ (or C).

Once all the alphabetic characters have been counted print out your count, for example:

Please enter your string: Bob is a palindrome

 A  B  C  D  E  F  G  H  I  J  K  L  M  N  O  P  Q  R  S  T  U  V  W  X  Y  Z
 2  2  0  1  1  0  0  0  2  0  0  1  1  1  2  1  0  1  1  0  0  0  0  0  0  0

You can put them all on one line like this or print them vertically... your choice.  You should end up with one file that contains both parts.  Please upload that to Canvas.

--------------------------------------------------------------------------------------------------------------------------
== We're Using GitHub Under Protest ==

This project is currently hosted on GitHub.  This is not ideal; GitHub is a
proprietary, trade-secret system that is not Free and Open Souce Software
(FOSS).  We are deeply concerned about using a proprietary system like GitHub
to develop our FOSS project. I have a [website](https://bellKevin.me) where the
project contributors are actively discussing how we can move away from GitHub
in the long term.  We urge you to read about the [Give up GitHub](https://GiveUpGitHub.org) campaign 
from [the Software Freedom Conservancy](https://sfconservancy.org) to understand some of the reasons why GitHub is not 
a good place to host FOSS projects.

If you are a contributor who personally has already quit using GitHub, please
email me at **bellKevin@pm.me** for how to send us contributions without
using GitHub directly.

Any use of this project's code by GitHub Copilot, past or present, is done
without our permission.  We do not consent to GitHub's use of this project's
code in Copilot.

![Logo of the GiveUpGitHub campaign](https://sfconservancy.org/img/GiveUpGitHub.png)

<p align="right">(<a href="#readme-top">back to top</a>)</p>
