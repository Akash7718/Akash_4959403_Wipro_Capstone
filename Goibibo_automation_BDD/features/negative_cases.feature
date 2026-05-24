Feature: Negative Test Cases
  As a user I want to verify the system rejects invalid inputs

  @negative
  Scenario: Booking fails with empty guest details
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
    And I fill guest details from Excel negative row "1"
    And I fill pincode and state from Excel negative row "1"
    Then proceed to payment should be blocked

  @negative
  Scenario: Payment fails with invalid card details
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
    And I fill guest details from Excel negative row "2"
    And I fill pincode and state from Excel negative row "2"
    And I check save billing details and confirm
    And I proceed to payment
    And I select card payment option
    And I fill invalid card details from Excel negative row "2"
    And I click pay button
    Then payment should be rejected or show error
