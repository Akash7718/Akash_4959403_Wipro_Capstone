Feature: End-to-End Hotel Booking
  As a user I want to search, select, and book a hotel on Goibibo with card payment

  @e2e
  Scenario: Complete hotel booking from search to payment
    Given I open Goibibo website
    And I close the initial popup
    When I click on Hotels menu
    And I enter the city
    And I click search hotels
    And I close hotel listing popups
    And I apply filters
    And I click the first hotel
    And I switch to hotel detail window
    And I close the hotel detail popup
    And I select the first room
    And I fill guest details from Excel row "1"
    And I fill pincode and state from Excel row "1"
    And I check save billing details and confirm
    And I proceed to payment
    And I select card payment option
    And I fill card details from Excel row "1"
    And I click pay button
    Then the booking flow completes successfully
