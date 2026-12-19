# Part VI: The Foundations of Culture - Notes from the Beginner Class 2023

> Text copied verbatim from `wip/Content.docx` (vvvv Beginner Class, Summer 2023), sessions 6 and 11, for the chapters of Part VI they match. Screenshots are not included. Raw material, not chapter drafts.

## 6.5 Channels / Global Channels

From session 6, "Building User Interfaces":

**Channels**

Using channels we can make use of data binding upstream from multiple locations inside vvvv. It is your frist confrontation with the concept of data being sent upstream via a dashed line and we will explore this concept more, when it comes to programming with objects created from classes. What you basically need to know now - channels can be read and set from anywhere inside your patch using methods that operate on the output of the channel node. In this example the SetValue operation will be executed then the value on the IOBox changes, therefore the last changed value will be available on the operation "Value".

## 6.6 Building User Interfaces (ImGui)

From session 6, "Building User Interfaces":

**ImGui**

Channels allow to implement real-time interfaces using ImGui, a new library integrated in vvvv gamma since the newst version 5. It is a huge and widely known method for building user interfaces in applications and games, that allows to really simply create powerful settings for applications in vvvv. To render anything ImGui related, we need to use the ImGui region, in which we patch the user interface. Another region called window can be used to have the interface inside a re-positionable window. Finally the interface is rendered using a SkiaRenderer which can be sent as an overlay into the 3D scene.

Also inside of the ImGUi region, we can use nodes to detect events. For example we can detect if the interface is active or hovered to send this value into a channel, which we use to disable the camera on the scene. Also we can detect if the mouse is double-clicked, to show and hide the interface.

There are lots of more examples using ImGui, so check out the help browser to explore all the other widgets and also their styling options.

## 6.2 File Access

From session 11, "Data Visualization":

**Data from CSV**

Using the FileReader node you can get data inside a CSV, which can be generated from a normal spreadsheet tool like Excel. In this example we have used the yearly survey data from vvvv users in the year 2016. In the end the SplitToLines and the looped Split node will create a spread of spreads - with the outer spread representing the rows and the inner spreads representing the columns.

**Managing Data**

To manage the data returned from the spreadsheet, we can make use of serveral regions to sort, group and select data, depending on certain parameters. I understand that these regions are a bit cumbersome at this point, but the will be re-worked in the future for better usability and readability. In our example, we

- Just get a single slice of the spread inside the spread
- Group it by using the same grouping argument like the content of the slice itselt, in this case the slices with the same name will be added to groups
- Order them by the key of the group, which will order the groups alphabetically
- Finally count all slices inside the groups and return a total number, how many times the answers occur in the data set.

Finally this data is used to generate percentual amounts depening on the total numbers of answer, which are fed into the PieChart that we have created before as a Process Node.

## 6.8 Networking Protocols

From session 11, "Data Visualization". Session 10, "Network Protocols", was Rosi's session and has no text in the document.

**HTTP Requests**

Besides generating data from files on your hard drive, you can also make use of so-called HTTP requests (Hypertext Transfer Protocol), which are in fact nothing else then accessing a website in your browser. A HTTP request always returns a response to its call, which in the case of typing in a URL for a website just returns the website as HTML code. HTTP request can therefore also return data through URLs. This is mostly referred to "calling an API" and there are lots and lots of these publicly available.

In our case we are calling the public API of Wiener Linien, the public transport and make a prototype / visualization for a concept and project by Ilina Kokaleska and Julia Kunert. Its a public display for the next departure time of a tram station in Vienna, consisting of ten huge spheres of which the front side is translucent and the other side is not. Depending on the countdown until the next departure, they rotate by 180 degrees and visualise the minutes until the next tube leaves the station.

- https://www.seelab.wien/zeitkugeln/

In vvvv you can easily send HTTP requests with the library VL.SimpleHTTP by sebescudie:

- nuget install VL.SimpleHTTP

Afterwards you can use the node Request (Async) to send an HTTP request, of which you can access the reponse on the output pin. In our case we are calling the URL that returns a JSON with all public data for a specific bus station in Vienna.

## 6.4 Data Structures (JSON, XML)

From session 11, "Data Visualization", following the HTTP request above:

**Accessing Data in XMLs**

The output of HTTP request is mostly in the JSON format, which you can also see in the screenshot above. In vvvv we don't have a proper convenient node set for accessing data in JSONs, but for XML instead. Therefore we need to parse the data returned from the API to XML.

Afterwards you can make use of several nodes to access the data inside the XML. Please refer to the help patches tagges with "XML" in the help browser for more examples.

In our case we crawl through all elements inside the XML returned from the API, until we get to the single Integer that indicates the countdown until the next bus departure, and which we then use to control the rotation of the spheres in 3D space.
