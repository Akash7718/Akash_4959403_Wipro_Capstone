Feature: Positive Test Cases
  As a user I want to verify key booking steps work correctly

  @positive
  Scenario: Hotel search returns results
    Given I open Goibibo website
    And I close the initial popup
    When I click on Hotels menu
    And I enter the city
    And I click search hotels
    And I close hotel listing popups
    Then hotels are displayed in search results

  @positive
  Scenario: Room selection works for first hotel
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
    Then room selection is successful

  @positive
  Scenario: Guest details form accepts valid data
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
    And I fill guest details from Excel row "2"
    And I fill pincode and state from Excel row "2"
    And I check save billing details and confirm
    Then guest details are accepted successfully
