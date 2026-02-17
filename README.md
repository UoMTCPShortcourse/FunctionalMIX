SmartMind UI&AI group, Department of Town & Country Planning, Uni of Moratuwa, Sri Lanka

Live / Work / Visit Functional Mix Visualizer

This project generates urban functional mix visualizations based on parcel-level floor area data. It implements the Live–Work–Visit analytical framework commonly used in urban morphology and mixed-use studies to measure and visualize how land is functionally distributed within a study area.

The system transforms plot-level floor area data into two key analytical outputs:

Functional Mix Map (GIS RGB representation)
Each parcel is colored based on the proportional balance of:

Live (Residential)

Work (Employment)

Visit (Services, retail, recreation, etc.)

Colors follow the standard ternary mapping:

Red → Live

Green → Visit

Blue → Work

Mixed parcels appear as blended colors.

Live / Work / Visit Ternary Triangle
Each parcel is plotted as a point inside a ternary diagram representing its functional composition.
The triangle visually reveals dominance patterns, balance zones, and clustering of urban activities.

Purpose

This tool supports:

Mixed-use urban analysis

Functional diversity measurement

Parcel-level spatial structure interpretation

Comparative city morphology studies

Planning and land-use diagnostics

It provides a reproducible and automated workflow from raw floor area data to publication-ready graphics.

Input Requirements

A CSV file containing parcel-level proportions or floor area values for:

Live

Work

Visit

The system automatically:

normalizes proportions

validates totals

converts ternary composition to spatial coordinates

generates visualization outputs

Outputs

Functional Mix Map (GIS visualization)

Live / Work / Visit Triangle (PNG)

Publication-style ternary background with plotted parcel points

Features

Paper-style ternary color palette

Automatic proportion normalization

Boundary-safe point placement

Customizable titles and styling

High-resolution export

Web interface for CSV upload and visualization

*Applications

Urban planning research
Spatial morphology analysis
Land-use structure mapping
Mixed-use development assessment
Comparative city studies
