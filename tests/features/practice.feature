@ui
Feature: Automation practice
  Background:
    Given the practice page is ready

  @smoke
  Scenario: Enter contact details
    When I enter "Amit" "amit@example.org" "9876543210"
    Then the entered contact details and multiline address are retained

  @testrun
  Scenario: Change gender and weekdays
    When I change male to female and clear Monday after selecting Monday and Friday
    Then only female and Friday remain checked

  Scenario: Select country and multiple colors
    When I choose India and red and blue
    Then all three choices are retained

  @smoke
  Scenario: Reversible dynamic button
    When I press START
    Then STOP appears and restores START when pressed

  Scenario Outline: Handle <kind> with <action>
    When I <action> the <kind> dialog
    Then its message is "<message>" and the result is "<result>"
    Examples:
      | kind    | action | message                 | result                         |
      | alert   | accept | I am an alert box!      | none                           |
      | confirm | accept | Press a button!         | You pressed OK!                |
      | confirm | cancel | Press a button!         | You pressed Cancel!            |
      | prompt  | accept | Please enter your name: | Hello Amit! How are you today? |
      | prompt  | cancel | Please enter your name: | User cancelled the prompt.     |

  Scenario Outline: Open <count> external windows
    When I open <count> external windows
    Then the hosts are "<hosts>"
    Examples:
      | count | hosts                          |
      | 1     | www.pavantestingtools.com      |
      | 2     | www.selenium.dev playwright.dev |

  @smoke
  Scenario: Dynamic process metrics
    Then each process summary matches its named table cell

  Scenario: Book catalogue
    Then Learn Selenium by Amit costs 300

  Scenario: Paginated product selection
    When I select Bluetooth Speaker on page two
    Then only that product is checked

  Scenario Outline: Pick day 15 in <field>
    When I pick day 15 in <field>
    Then the date matches "<format>"
    Examples:
      | field      | format   |
      | datepicker | %m/%d/%Y |
      | txtDate    | %d/%m/%Y |

  Scenario Outline: Date range ending <end>
    When I enter a range from 2026-01-10 to <end>
    Then the range reports "<message>"
    Examples:
      | end        | message                              |
      | 2026-01-17 | You selected a range of 7 days.      |
      | 2026-01-08 | End date must be after start date.   |

  Scenario: Drag and drop
    When I drag the draggable onto the target
    Then the target confirms the drop

  Scenario: Footer form sections
    When I enter distinct text and click Submit in each section
    Then each section retains its own value

  Scenario: Footer navigation
    Then the three practice footer links point to the expected routes

  Scenario: Open and nested shadow roots
    When I edit the shadow input and check its box
    Then both values persist and the nested category is Laptops

  Scenario: Double click copy
    When I double click Copy Text
    Then the second field contains the first field text

  Scenario Outline: Upload <mode> files
    When I upload <mode> text files
    Then the upload status lists each file and size
    Examples:
      | mode     |
      | single   |
      | multiple |

  Scenario: Hover menu
    When I hover over Point Me
    Then both shopping links appear

  Scenario: Price range keyboard control
    When I increase the lower price by one
    Then the price range reads $76 to $300

  Scenario: Load additional dropdown items
    When I scroll beyond the initial options and select Item 110
    Then the dropdown shows Item 110

  Scenario: SVG shapes
    Then the circle, rectangle and triangle have the expected colors
