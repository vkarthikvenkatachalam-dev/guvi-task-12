import time

from selenium.webdriver.common.by import By


def test_validation(launch_browser):
    driver = launch_browser
    driver.implicitly_wait(2)
    courses_parent=driver.find_element(By.XPATH,"//a[text()='Courses']/parent::*")
    print("parents of courses:",courses_parent.tag_name)
    first_child=driver.find_element(By.XPATH,"//a[text()='Courses']/parent::*/*[1]")
    print("first child of courses",first_child.tag_name)
    second_sibling=driver.find_element(By.XPATH,"//a[text()='Courses']/following-sibling::*[2]")
    print("second sibling of courses",second_sibling.text)
    parent_of_href=driver.find_element(By.XPATH,"//a[@href='/courses']/parent::*")
    print("parent of href",parent_of_href.tag_name)
    ancestors=driver.find_elements(By.XPATH,"//p[text()='LIVE Classes']/ancestor::*")
    print("ancestors of live classes")
    for elem in ancestors:
        print("-",elem.tag_name)
    following_sibling=driver.find_elements(By.XPATH,"//p[text()='Practice']/following-sibling::*")
    print("following sibling of practice:")
    for sib in following_sibling:
        print("-",sib.text)
    preceding_element=driver.find_elements(By.XPATH,"//p[text()='Resources']/preceding::*")
    print("preceding element:")
    for pre in preceding_element:
        print("-",pre.tag_name)
    driver.quit()




