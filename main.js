console.log("Script loaded!");

const width = 900;
const height = 500;
const margin = { top: 40, right: 140, bottom: 60, left: 90 };

const innerWidth = width - margin.left - margin.right;
const innerHeight = height - margin.top - margin.bottom;

const svg = d3.select("#vis")
  .append("svg")
  .attr("width", width)
  .attr("height", height)
  .append("g")
  .attr("transform", `translate(${margin.left}, ${margin.top})`);

// Sequential loading using standard d3.csv and .then()
d3.csv("FL_ZHVI_2017_onwards.csv", d => ({
    RegionName: d.RegionName,
    Date: new Date(d.Date),
    Value: +d.HomeValue
})).then(zhviData => {
    
    d3.csv("FL_ZORI_2017_onwards.csv", d => {
        // Log the raw row once so you can see its column keys in the console
        return {
            RegionName: d.RegionName,
            Date: new Date(d.Date),
            Value: +d.RentIndex // If your column is named differently (e.g. d.Value, d.ZORI), change it here!
        };
    }).then(zoriData => {
        console.log("ZHVI rows:", zhviData.length, "| ZORI rows:", zoriData.length);
        console.log("Sample ZORI row parsed:", zoriData[0]);

        const targetCities = ["Miami", "Orlando", "Tampa", "Jacksonville", "Naples"];

        let currentMetric = "ZHVI";
        let currentCity = "All";

        function updateChart() {
            let activeData = (currentMetric === "ZHVI") ? zhviData : zoriData;

            let filteredData = activeData.filter(d => targetCities.includes(d.RegionName));
            if (currentCity !== "All") {
                filteredData = filteredData.filter(d => d.RegionName === currentCity);
            }

            svg.selectAll("*").remove();

            const xScale = d3.scaleTime()
              .domain(d3.extent(activeData, d => d.Date))
              .range([0, innerWidth])
              .nice();

            const yScale = d3.scaleLinear()
              .domain([
                  d3.min(filteredData, d => d.Value) * 0.9, 
                  d3.max(filteredData, d => d.Value) * 1.05
              ])
              .range([innerHeight, 0])
              .nice();

            const colorScale = d3.scaleOrdinal(d3.schemeCategory10)
              .domain(targetCities);

            svg.append("g")
              .attr("class", "x axis")
              .attr("transform", `translate(0, ${innerHeight})`)
              .call(d3.axisBottom(xScale));

            svg.append("g")
              .attr("class", "y axis")
              .call(d3.axisLeft(yScale));

            const yLabelText = (currentMetric === "ZHVI") ? "Home Value Index (ZHVI $)" : "Observed Rent Index (ZORI $)";
            svg.append("text")
              .attr("transform", "rotate(-90)")
              .attr("y", -65)
              .attr("x", -innerHeight / 2)
              .attr("text-anchor", "middle")
              .style("fill", "#fff")
              .text(yLabelText);

            const nestedData = d3.group(filteredData, d => d.RegionName);

            const lineGenerator = d3.line()
              .x(d => xScale(d.Date))
              .y(d => yScale(d.Value))
              .curve(d3.curveMonotoneX);

            svg.selectAll(".city-line")
              .data(nestedData)
              .join("path")
              .attr("class", "city-line")
              .attr("d", ([key, values]) => lineGenerator(values))
              .attr("stroke", ([key]) => colorScale(key));
        }

        updateChart();

        document.querySelector("#metric-select").addEventListener("change", (event) => {
            currentMetric = event.target.value;
            updateChart();
        });

        document.querySelector("#city-select").addEventListener("change", (event) => {
            currentCity = event.target.value;
            updateChart();
        });

    }).catch(error => console.error("ZORI error:", error));
}).catch(error => console.error("ZHVI error:", error));