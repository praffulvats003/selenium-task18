Feature: Zenclass Login and Logout

  Background:
    Given the user is on the Zenclass login page

  # ── Positive Scenarios ────────────────────────────────────────────────────

  Scenario: Validate username input box is visible
    Then the username input box should be visible

  Scenario: Validate password input box is visible
    Then the password input box should be visible

  Scenario: Validate login button is visible
    Then the login button should be visible

  Scenario: Successful login with valid credentials
    When the user enters valid username and password
    And the user clicks the login button
    Then the dashboard should be loaded successfully

  Scenario: Validate logout functionality
    When the user enters valid username and password
    And the user clicks the login button
    Then the dashboard should be loaded successfully
    When the user clicks the logout button
    Then the user should be redirected to the login page

  # ── Negative Scenarios ────────────────────────────────────────────────────

  Scenario: Unsuccessful login with invalid credentials
    When the user enters invalid username and password
    And the user clicks the login button
    Then an error message should be displayed

  Scenario: Unsuccessful login with wrong password only
    When the user enters valid username and invalid password
    And the user clicks the login button
    Then an error message should be displayed

  Scenario: Login with empty username and password
    When the user clicks the login button
    Then the user should remain on the login page

  Scenario: Login with empty password only
    When the user enters valid username only
    And the user clicks the login button
    Then the user should remain on the login page
