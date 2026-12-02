# Feature: Movie Ticket Booking

## Scenario 1: Successful booking
Given a movie has 20 available seats
And a customer is 25 years old
When the customer books 2 tickets
Then the booking is successful
And 18 seats remain available

## Scenario 2: Minimum valid age
Given a movie has 10 available seats
And a customer is 13 years old
When the customer books 1 ticket
Then the booking is successful
And 9 seats remain available

## Scenario 3: Booking all seats
Given a movie has 5 available seats
And a customer is 20 years old
When the customer books 5 tickets
Then the booking is successful
And 0 seats remain available

## Scenario 4: Underage customer
Given a movie has 20 available seats
And a customer is 12 years old
When the customer books 2 tickets
Then the booking is rejected
And 20 seats remain available

## Scenario 5: Zero ticket quantity
Given a movie has 20 available seats
And a customer is 25 years old
When the customer books 0 tickets
Then the booking is rejected
And 20 seats remain available

## Scenario 6: Negative ticket quantity
Given a movie has 20 available seats
And a customer is 25 years old
When the customer books -1 tickets
Then the booking is rejected
And 20 seats remain available

## Scenario 7: Insufficient seats
Given a movie has 3 available seats
And a customer is 25 years old
When the customer books 4 tickets
Then the booking is rejected
And 3 seats remain available

## Scenario 8: Sold-out movie
Given a movie has 0 available seats
And a customer is 25 years old
When the customer books 1 ticket
Then the booking is rejected
And 0 seats remain available

## Scenario 9: Booking after selling out
Given a movie has 2 available seats
And a customer is 25 years old
When the customer books 2 tickets
Then the booking is successful
And 0 seats remain available
When the customer tries to book 1 more ticket
Then the booking is rejected
And 0 seats remain available
