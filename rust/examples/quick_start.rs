use crawlora_flightradar24::{
    Client, Flightradar24AircraftFamiliesParams, ModelFlightradar24Flightradar24ResponseDoc,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .flightradar24
        .aircraft_families(Default::default())
        .await?;
    let data: ModelFlightradar24Flightradar24ResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
